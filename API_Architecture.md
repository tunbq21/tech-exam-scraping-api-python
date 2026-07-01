# Standard API Architecture with Redis

This diagram illustrates a standard API system architecture utilizing Redis for caching and rate limiting, similar to the concepts introduced in the bonus features.

```mermaid
sequenceDiagram
    participant C as Client (Bot/User)
    participant LB as Load Balancer
    participant F as FastAPI Server
    participant R as Redis (Cache / Rate Limit)
    participant D as Database (JSON)
    participant E as External API (REST Countries)

    C->>LB: 1. Send Request (GET /books)
    LB->>F: 2. Route Request
    
    %% Rate Limiting Check
    F->>R: 3. Check Rate Limit (IP)
    alt Rate Limit Exceeded
        R-->>F: Limit Reached
        F-->>C: 429 Too Many Requests
    else Limit OK
        R-->>F: Allowed
        
        %% API Auth Check (For POST/DELETE)
        opt If POST/DELETE
            F->>F: Verify X-API-Key Header
        end
        
        %% Data Fetching with Cache
        F->>D: 4. Fetch Inventory Data
        D-->>F: Return Books Data
        
        %% External API (e.g. Part 2 background process)
        opt If enriching data (Country missing)
            F->>R: Check Country Cache
            alt Cache Hit
                R-->>F: Return Country Data
            else Cache Miss
                F->>E: Fetch REST Countries API
                E-->>F: Return Data
                F->>R: Save to Cache
            end
        end
        
        F-->>LB: 5. Return JSON Response
        LB-->>C: 200 OK (Books Data)
    end
```
