package com.example.ratelimit;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;

@SpringBootApplication
public class RateLimitDemoApiApplication {

    public static void main(String[] args) {
        SpringApplication.run(
            RateLimitDemoApiApplication.class, args
        );
    }
}