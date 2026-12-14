# Chapter 7 – Storage Architecture

## 1. Introduction

The Task Manager application needs a suitable storage architecture to manage users, tasks, cache data and flexible information.

The proposed architecture uses SQL as the primary database and Redis as a cache system.

## 2. Data Classification

### A. Primary Data

Primary data includes:
- User information
- User accounts
- Task titles and descriptions
- Task status
- Task creation and update dates

**Storage:** SQL Database (SQLite)

**Reason:** SQL databases provide structured data storage, relationships, data consistency and reliable queries.

### B. Cache Data

Cache data includes:
- Frequently accessed task lists
- Temporary user session information
- Frequently requested reports

**Storage:** Redis

**Reason:** Redis stores data in memory and provides fast access. It reduces repeated database queries and improves application performance.

### C. Variable Data

Variable data includes:
- Optional task metadata
- Flexible task attributes
- Additional information that may change between tasks

**Storage:** SQL JSON fields for the current project.

**Alternative:** MongoDB can be used if the application needs large amounts of flexible, unstructured data.

**Reason:** JSON fields provide flexibility without requiring another database for the current Task Manager.

## 3. Database Selection

| Technology | Purpose | Reason |
|---|---|---|
| SQL (SQLite) | Primary data | Structured data and relationships |
| Redis | Cache | Fast in-memory access |
| MongoDB | Optional flexible data | Flexible document structure |

### Why SQL?

Users and tasks have clear relationships and structured fields. SQL is suitable for storing this information consistently.

### Why Redis?

Redis is suitable for frequently accessed temporary data because it provides fast access and reduces database workload.

### Why MongoDB?

MongoDB is useful when data has a flexible document structure. However, it is not necessary for the current project because task data is mostly structured.

NoSQL is not always better than SQL. The choice depends on application requirements.

## 4. Storage Architecture

```text
             Task Manager API
                    |
          ---------------------
          |         |         |
       Primary    Cache    Variable
        Data       Data      Data
          |         |         |
         SQL      Redis    SQL JSON
       (SQLite)             Fields
```

## 5. Conclusion

The recommended storage architecture uses SQLite for primary data, Redis for caching and SQL JSON fields for flexible task information.

This design is simple, cost-effective and suitable for the current Task Manager application.

Redis and MongoDB are optional technologies and are not currently implemented in the project.
