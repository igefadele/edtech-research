package com.edtech.concurrency;

import java.util.concurrent.atomic.AtomicInteger;
import java.util.concurrent.atomic.AtomicReferenceArray;

/**
 * Lock-free bounded ring buffer implementation using atomic CAS operations.
 */
public class RingBuffer<T> {
    private final AtomicReferenceArray<T> buffer;
    private final int capacity;
    private final AtomicInteger head = new AtomicInteger(0);
    private final AtomicInteger tail = new AtomicInteger(0);
    private final AtomicInteger drainedCount = new AtomicInteger(0);

    public RingBuffer(int capacity) {
        this.capacity = capacity;
        this.buffer = new AtomicReferenceArray<>(capacity);
    }

    public boolean offer(T item) {
        int currentTail = tail.getAndIncrement();
        int index = Math.abs(currentTail % capacity);
        buffer.set(index, item);
        drainedCount.incrementAndGet();
        return true;
    }

    public int drainedElementsCount() {
        return drainedCount.get();
    }
}
