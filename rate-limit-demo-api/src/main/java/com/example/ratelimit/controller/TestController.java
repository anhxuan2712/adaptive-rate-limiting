
package com.example.ratelimit.controller;

import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

import java.time.Instant;
import java.util.Map;

@RestController
@RequestMapping("/api")
public class TestController {

    @GetMapping("/hello")
    public Map<String, Object> hello() {
        return Map.of(
                "message", "Hello from Rate Limiting Demo API",
                "service", "rate-limit-demo-api",
                "status", "UP",
                "timestamp", Instant.now().toString()
        );
    }

    @GetMapping("/load-test")
    public Map<String, Object> loadTest(
            @RequestParam(defaultValue = "100") int delayMs) {

        if (delayMs < 0 || delayMs > 5000) {
            throw new IllegalArgumentException(
                    "delayMs must be between 0 and 5000"
            );
        }

        long startTime = System.nanoTime();

        try {
            Thread.sleep(delayMs);
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
            throw new IllegalStateException(
                    "Request processing was interrupted", e
            );
        }

        long processingTimeMs =
                (System.nanoTime() - startTime) / 1_000_000;

        return Map.of(
                "service", "rate-limit-demo-api",
                "message", "Load test completed",
                "requestedDelayMs", delayMs,
                "processingTimeMs", processingTimeMs,
                "timestamp", Instant.now().toString()
        );
    }
}
