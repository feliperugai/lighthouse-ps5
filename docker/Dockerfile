# Lighthouse for the PlayStation 5 - everything the build needs. ./build.sh makes it and runs it.
#
# SPDX-License-Identifier: MIT

# The compiler: LLVM's official release, of which only what the build calls is kept
FROM ubuntu:24.04@sha256:562111b88caa79c71391c0c4d3c2114a7d5c35915c20561fd893cb1e07929e6b AS llvm
RUN apt-get update -qq && apt-get install -y -qq --no-install-recommends binutils ca-certificates curl xz-utils
ADD --checksum=sha256:54ec30358afcc9fb8aa74307db3046f5187f9fb89fb37064cdde906e062ebf36 \
    https://github.com/llvm/llvm-project/releases/download/llvmorg-18.1.8/clang+llvm-18.1.8-x86_64-linux-gnu-ubuntu-18.04.tar.xz \
    /tmp/llvm.tar.xz
RUN mkdir -p /tmp/llvm /llvm/bin /llvm/lib \
    && tar -xJf /tmp/llvm.tar.xz -C /tmp/llvm --strip-components=1 --wildcards \
        '*/bin/clang-18' '*/bin/lld' '*/bin/llvm-ar' '*/bin/llvm-nm' '*/bin/llvm-objcopy' \
        '*/bin/llvm-config' '*/bin/llvm-profdata' '*/lib/clang' \
    && cd /tmp/llvm/bin \
    && strip --strip-unneeded clang-18 lld llvm-ar llvm-nm llvm-objcopy llvm-config llvm-profdata \
    && mv clang-18 /llvm/bin/clang && mv lld /llvm/bin/ld.lld \
    && mv llvm-ar llvm-nm llvm-objcopy llvm-config llvm-profdata /llvm/bin/ \
    && mv ../lib/clang /llvm/lib/ \
    && cd /llvm/bin \
    && ln -s clang clang++ && ln -s clang clang-cpp && ln -s clang llvm-clang++ \
    && ln -s llvm-ar llvm-ranlib && ln -s llvm-objcopy llvm-strip

FROM ubuntu:24.04@sha256:562111b88caa79c71391c0c4d3c2114a7d5c35915c20561fd893cb1e07929e6b
RUN apt-get update -qq \
    && apt-get install -y -qq --no-install-recommends \
        ca-certificates cmake curl g++ gcc git libbz2-dev make ninja-build pkg-config \
        python3 python3-numpy python3-pil xz-utils zlib1g-dev \
    && rm -rf /var/lib/apt/lists/* \
    && git config --system --add safe.directory '*'
# The PS5's SDK and Vulkan driver, built (SOURCES.md in it says from what). ./build.sh fetches it.
COPY --from=toolchain ps5-toolchain-1.tar.xz /tmp/
RUN tar -xJf /tmp/ps5-toolchain-1.tar.xz -C /opt && rm /tmp/ps5-toolchain-1.tar.xz
COPY --from=llvm /llvm /opt/ps5-toolchain/llvm
# (LLVM's release is made for an older Ubuntu, which had libtinfo5; the link looks for the builtins where LLVM used to
# have them)
RUN cd /opt/ps5-toolchain/llvm/lib/clang/18/lib && mkdir linux \
    && cp x86_64-unknown-linux-gnu/libclang_rt.builtins.a linux/libclang_rt.builtins-x86_64.a
RUN cp /opt/ps5-toolchain/lib/libtinfo.so.5 /usr/local/lib/ && ldconfig \
    && /opt/ps5-toolchain/llvm/bin/clang --version && /opt/ps5-toolchain/llvm/bin/ld.lld --version
ENV PS5_STACK=/opt/ps5-toolchain PS5_DEPS=/w/deps PS5_BUILD_DIR=/w/build/game PS5_DIST_DIR=/w/dist
WORKDIR /src
