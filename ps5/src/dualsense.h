/*
 * Lighthouse for the PlayStation 5 - the DualSense beyond its buttons: the adaptive
 * triggers, the speaker, the haptics, the motion sensor. Player 0's controller.
 *
 * Each turns itself off, for good, if the title did not survive its first use: a file in the
 * data folder is there while it is being tried.
 * SPDX-License-Identifier: GPL-3.0-or-later
 */
#pragma once

#include <stdbool.h>
#include <stdint.h>

#ifdef __cplusplus
extern "C" {
#endif

enum ds_trigger_mode {
   DS_TRIGGER_OFF = 0,
   DS_TRIGGER_FEEDBACK = 1,  /* a: where it begins, 0..9; b: how hard, 1..8 */
   DS_TRIGGER_WEAPON = 2,    /* a: where it begins, 2..7; b: where it gives, ..8; c: how hard, 1..8 */
   DS_TRIGGER_VIBRATION = 3, /* a: where it begins, 0..9; b: how hard, 1..8; c: Hz */
};

/* right: R2, else L2. */
void ds_trigger(bool right, enum ds_trigger_mode mode, uint8_t a, uint8_t b, uint8_t c);

void ds_light(uint8_t red, uint8_t green, uint8_t blue);

/* Mixes a sound (48 kHz, one channel) into what the speaker, or the haptics, is playing.
 * Never waits. Opening the haptics ends the ordinary rumble; ds_haptics_off brings it back. */
void ds_speaker(const int16_t *samples, int count);
void ds_haptics(const int16_t *samples, int count);
void ds_haptics_off(void);

/* How far the controller has turned since the last call, in radians: up, left, and to the
 * left about the way it points. False when it cannot be told. */
bool ds_turned(float turned[3]);

#ifdef __cplusplus
}
#endif
