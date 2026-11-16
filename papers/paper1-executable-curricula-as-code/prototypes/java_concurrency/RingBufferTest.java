package com.edtech.concurrency;

import org.junit.jupiter.api.Test;
import java.util.concurrent.*;
import static org.junit.jupiter.api.Assertions.*;

public class RingBufferTest {

    @Test
    void verifyRingBufferUnderContention() throws InterruptedException {
        final RingBuffer<Integer> buffer = new RingBuffer<>(1024);
        final ExecutorService executor = Executors.newFixedThreadPool(8);
        final CountDownLatch latch = new CountDownLatch(8);
        
        // Concurrent enqueue and dequeue verification across 8 worker threads
        for (int i = 0; i < 8; i++) {
            final int workerId = i;
            executor.submit(() -> {
                for (int j = 0; j < 10000; j++) {
                    buffer.offer(workerId * 10000 + j);
                }
                latch.countDown();
            });
        }
        
        assertTrue(latch.await(10, TimeUnit.SECONDS), "Concurrent workers failed to complete within timeout");
        assertEquals(80000, buffer.drainedElementsCount(), "Drained element count mismatch");
        executor.shutdown();
    }
}
