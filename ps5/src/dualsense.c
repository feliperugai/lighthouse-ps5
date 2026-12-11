/* See dualsense.h. SPDX-License-Identifier: GPL-3.0-or-later */
#include "dualsense.h"

#include "platform.h"

#include <fcntl.h>
#include <pthread.h>
#include <stdio.h>
#include <string.h>
#include <unistd.h>

int scePadSetTriggerEffect(int32_t handle, const void *effect);
int scePadSetMotionSensorState(int32_t handle, bool on);
int scePadSetVibrationMode(int32_t handle, int32_t mode);
int sceAudioOutInit(void);
int sceAudioOutOpen(int32_t user, int32_t type, int32_t index, uint32_t grain, uint32_t rate, uint32_t format);
int sceAudioOutOutput(int32_t port, const void *samples);
int sceAudioOutClose(int32_t port);

/* ------------------------------------------------------------------ what was fatal once */

/* A feature's first use happens between these two. A title that did not come back from it
 * leaves the file behind, and the next one leaves the feature alone. */
static bool
trial_begin(const char *name)
{
   char path[256];
   snprintf(path, sizeof(path), "%s/.dualsense-%s", ps5_data_dir(), name);
   if (access(path, F_OK) == 0) {
      say("dualsense: %s did not work the last time: left off (delete %s to try it again)", name, path);
      return false;
   }
   const int file = open(path, O_WRONLY | O_CREAT, 0666);
   if (file >= 0) {
      (void)fsync(file);
      close(file);
   }
   return true;
}

static void
trial_end(const char *name)
{
   char path[256];
   snprintf(path, sizeof(path), "%s/.dualsense-%s", ps5_data_dir(), name);
   (void)unlink(path);
}

/* ------------------------------------------------------------------ the triggers */

struct trigger_command {
   int32_t mode;
   uint8_t padding[4];
   uint8_t data[48];
};

struct trigger_effect {
   uint8_t which; /* 1: L2, 2: R2 */
   uint8_t padding[7];
   struct trigger_command command[2];
};
_Static_assert(sizeof(struct trigger_effect) == 120, "the console's trigger effects are 120 bytes");

void
ds_trigger(bool right, enum ds_trigger_mode mode, uint8_t a, uint8_t b, uint8_t c)
{
   static int allowed = -1;
   const int32_t handle = pad_player_handle(0);
   if (handle < 0 || allowed == 0)
      return;
   const bool first = allowed < 0;
   if (first && !trial_begin("triggers")) {
      allowed = 0;
      return;
   }
   struct trigger_effect effect;
   memset(&effect, 0, sizeof(effect));
   effect.which = right ? 2 : 1;
   struct trigger_command *command = &effect.command[right ? 1 : 0];
   command->mode = mode;
   command->data[0] = a;
   command->data[1] = b;
   command->data[2] = c;
   const int result = scePadSetTriggerEffect(handle, &effect);
   if (first) {
      trial_end("triggers");
      allowed = 1;
      say("dualsense: scePadSetTriggerEffect gave 0x%08x", (unsigned)result);
   }
}

void
ds_light(uint8_t red, uint8_t green, uint8_t blue)
{
   pad_light_bar(red, green, blue);
}

/* ------------------------------------------------------------------ the motion sensor */

bool
ds_turned(float turned[3])
{
   static int allowed = -1;
   static int32_t started = -1;
   const int32_t handle = pad_player_handle(0);
   if (handle < 0 || allowed == 0)
      return false;
   if (started != handle) {
      const bool first = allowed < 0;
      if (first && !trial_begin("motion")) {
         allowed = 0;
         return false;
      }
      const int result = scePadSetMotionSensorState(handle, true);
      if (first) {
         trial_end("motion");
         allowed = 1;
         say("dualsense: scePadSetMotionSensorState gave 0x%08x", (unsigned)result);
      }
      started = handle;
   }
   return pad_turned(turned);
}

/* ------------------------------------------------------------------ the sounds */

#define GRAIN 256
#define HELD (48000 * 3) /* three seconds at the most */
#define ALREADY_INITIALISED ((int)0x8026000e)

struct stream {
   const char *name;
   int32_t type;
   uint32_t format; /* 0: one channel, 1: two */
   pthread_mutex_t lock;
   pthread_cond_t more;
   bool started, failed;
   int32_t waiting[HELD]; /* wider than a sample: several add up */
   int at, count;
};

static struct stream speaker = {"speaker", 4, 0, PTHREAD_MUTEX_INITIALIZER, PTHREAD_COND_INITIALIZER};
static struct stream haptics = {"haptics", 10, 1, PTHREAD_MUTEX_INITIALIZER, PTHREAD_COND_INITIALIZER};

static void *
stream_main(void *argument)
{
   struct stream *stream = argument;
   static const int16_t silence[GRAIN * 2] __attribute__((aligned(64)));
   int16_t grain[GRAIN * 2] __attribute__((aligned(64)));
   int32_t port = -1;

   if (trial_begin(stream->name)) {
      const int init = sceAudioOutInit();
      if (init >= 0 || init == ALREADY_INITIALISED)
         port = sceAudioOutOpen(pad_player_user(0), stream->type, 0, GRAIN, 48000, stream->format);
      say("dualsense: the %s's output is 0x%08x", stream->name, (unsigned)port);
      if (port >= 0 && stream == &haptics)
         say("dualsense: haptics mode gave 0x%08x", (unsigned)scePadSetVibrationMode(pad_player_handle(0), 1));
      if (port >= 0)
         (void)sceAudioOutOutput(port, silence);
      trial_end(stream->name);
   }
   if (port < 0) {
      pthread_mutex_lock(&stream->lock);
      stream->failed = true;
      stream->count = 0;
      pthread_mutex_unlock(&stream->lock);
      return NULL;
   }
   for (;;) {
      pthread_mutex_lock(&stream->lock);
      while (stream->count == 0)
         pthread_cond_wait(&stream->more, &stream->lock);
      for (int i = 0; i < GRAIN; i++) {
         int32_t value = 0;
         if (stream->count > 0) {
            value = stream->waiting[stream->at];
            stream->waiting[stream->at] = 0;
            stream->at = (stream->at + 1) % HELD;
            stream->count--;
         }
         value = value > 32767 ? 32767 : value < -32768 ? -32768 : value;
         if (stream->format == 0)
            grain[i] = (int16_t)value;
         else
            grain[i * 2] = grain[i * 2 + 1] = (int16_t)value;
      }
      const bool last = stream->count == 0;
      pthread_mutex_unlock(&stream->lock);
      /* blocks while the console plays the grain before */
      if (sceAudioOutOutput(port, grain) < 0)
         usleep(5000);
      if (last)
         (void)sceAudioOutOutput(port, silence);
   }
   return NULL;
}

static void
stream_play(struct stream *stream, const int16_t *samples, int count)
{
   if (pad_player_handle(0) < 0)
      return;
   pthread_mutex_lock(&stream->lock);
   if (!stream->failed && !stream->started) {
      pthread_t thread;
      stream->started = true;
      if (pthread_create(&thread, NULL, stream_main, stream) == 0)
         pthread_detach(thread);
      else
         stream->failed = true;
   }
   if (!stream->failed) {
      count = count > HELD ? HELD : count;
      for (int i = 0; i < count; i++)
         stream->waiting[(stream->at + i) % HELD] += samples[i];
      if (count > stream->count)
         stream->count = count;
      pthread_cond_signal(&stream->more);
   }
   pthread_mutex_unlock(&stream->lock);
}

void
ds_speaker(const int16_t *samples, int count)
{
   stream_play(&speaker, samples, count);
}

static bool haptics_on;

void
ds_haptics(const int16_t *samples, int count)
{
   const int32_t handle = pad_player_handle(0);
   if (handle < 0)
      return;
   if (!haptics_on && haptics.started && !haptics.failed)
      (void)scePadSetVibrationMode(handle, 1);
   haptics_on = true;
   stream_play(&haptics, samples, count);
}

void
ds_haptics_off(void)
{
   const int32_t handle = pad_player_handle(0);
   if (!haptics_on || handle < 0)
      return;
   haptics_on = false;
   (void)scePadSetVibrationMode(handle, 2); /* the two motors */
}
