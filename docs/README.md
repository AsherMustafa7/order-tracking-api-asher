# Module 01 – Introduction to APIs and HTTP

## Overview

This module introduces the fundamental concepts behind API development and communication between software applications.

The objective is to understand how applications communicate over the internet, how HTTP requests and responses work, how servers are identified, and how Python applications can interact with external APIs.

This module establishes the foundation for two industry-oriented projects:

1. **Courier Partner Integration Client** – Building a reusable Python library that communicates with a courier company's API.
2. **Unified Order Tracking API** – Building a centralized backend service using FastAPI that communicates with multiple courier services.

Before implementing either project, we first need to understand APIs, networking, HTTP, and data exchange.

---

# Part 1 – Understanding the Assignment

## 1.1 Project 1 – Courier Partner Integration Client

The first project involves developing a reusable Python library that communicates with a courier company's API.

Imagine an e-commerce company working with a courier company called FastShip.

Our Python application should be able to:

- Book a shipment.
- Track a shipment.
- Update a delivery address.
- Cancel a shipment.
- List shipments.

**Main technologies:**

- Python
- Requests
- pytest
- responses

The objective is to build a client library that can communicate with an external courier API reliably.

## 1.2 Project 2 – Unified Order Tracking API

Now imagine that the marketplace works with three different courier companies.

Instead of allowing its mobile application to communicate with all three courier services independently, we build a centralized backend API.

This API will:

- Create and manage orders.
- Validate incoming data.
- Fetch tracking information from multiple couriers simultaneously.
- Handle failures.
- Receive courier status updates through webhooks.

**Main technologies:**

- FastAPI
- Pydantic
- httpx
- pytest

The important distinction is that Project 1 teaches us how to consume an external API, while Project 2 teaches us how to build an API that other applications can consume.

Project 2 builds upon the concepts and experience gained in Project 1.

---

## 1.3 Learning Approach

The assignment is divided into three learning stages.

| Stage | What We Learn |
|---|---|
| Foundation | APIs, HTTP, clients, servers, JSON and requests |
| Project 1 | Building a reliable API client |
| Project 2 | Building a FastAPI backend service |

Within each milestone, we follow this learning cycle:

1. **Concept explanation** – Understand terminology, purpose and internal working.
2. **Small independent examples** – Write small programs to experiment with concepts.
3. **Implementation** – Apply what we have learned to the actual project.
4. **Testing and debugging** – Verify the implementation and understand failures.
5. **Git workflow** – Commit the feature, merge it into `develop`, and move to the next feature.

Java comparisons are also used wherever useful to connect the new Python and backend concepts with existing Java knowledge.

---

# Part 2 – Repository and Git Setup

## 2.1 Initial Repository

The initial repository was created as:

```text
Python_API_Fast_API
```

It initially contained the `main` branch.

Before starting feature development, we created a `develop` branch.

### Creating the Develop Branch

```powershell
git switch -c develop
```

This creates a new branch named `develop` and switches to it.

We then published the branch to GitHub:

```powershell
git push -u origin develop
```

The command completed successfully and GitHub confirmed that the new remote branch was created.

The `-u` option establishes the upstream tracking relationship between the local `develop` branch and `origin/develop`.

The branch structure at this point was:

```text
main
└── develop
```

## 2.2 Understanding the Branching Strategy

The intended workflow uses three types of branches.

| Branch | Purpose |
|---|---|
| `main` | Stable project version |
| `develop` | Integration branch for completed features |
| `feature/*` | Individual feature implementation |

The workflow is:

```text
main
  |
  | Create develop
  v
develop
  |
  | Create feature branch
  v
feature/feature_name
  |
  | Implement and test
  v
Merge into develop
  |
  v
develop updated
```

### Creating a Feature Branch

Before starting a new feature:

```powershell
git switch develop
git pull origin develop

git switch -c feature/feature_name
```

After implementation:

```powershell
git add .
git commit -m "feat: [Asher Mustafa]: actual commit"
```

When the feature is complete:

```powershell
git switch develop

git merge --no-ff feature/feature_name -m "[Asher Mustafa]: actual commit"

git push origin develop
```

The `--no-ff` option creates a merge commit rather than simply fast-forwarding the branch.

**Important:** Incomplete features should not be merged into `develop`. Each feature should be tested before merging.

## 2.3 Understanding Conventional Commits

During repository setup, we discussed the Conventional Commits convention.

Conventional Commits is a standardised way of writing Git commit messages.

Instead of writing arbitrary messages such as:

```powershell
git commit -m "made some changes"
```

We use a predictable structure:

```text
<type>(optional-scope): <description>
```

### Common Commit Types

| Type | Meaning | When to Use |
|---|---|---|
| `feat` | Feature | Adding new functionality |
| `fix` | Fix | Fixing a bug |
| `docs` | Documentation | Updating README or documentation |
| `refactor` | Refactoring | Improving code without changing functionality |
| `test` | Testing | Adding or modifying tests |
| `chore` | Maintenance | Configuration and maintenance tasks |

Example:

```powershell
git commit -m "feat(m01): explore HTTP status codes"
```

Here:

- `feat` indicates that we are adding functionality.
- `m01` identifies Milestone 1.
- `explore HTTP status codes` describes the change.

Our initially proposed convention was:

```powershell
git commit -m "feat: [Asher Mustafa]: implement HTTP requests"
```

Both approaches are understandable, but they are not the same standard.

The workbook recommends milestone-based Conventional Commits, for example:

```text
feat(m07): retry 503 with exponential backoff
```

It also recommends milestone-based feature branches such as:

```text
feature/m07-retries-backoff
```

For the project, we decided to follow the workbook's Conventional Commit format for individual feature commits, while retaining the preferred author-name format for merge commits:

```powershell
git merge --no-ff feature/m01-explore-http -m "[Asher Mustafa]: merge M01 Explore HTTP"
```

## 2.4 Why Use Two Separate Repositories?

The workbook specifies two separate repositories.

| Project | Repository Name |
|---|---|
| Project 1 | `courier-client-asher` |
| Project 2 | `order-tracking-api-asher` |

This separation keeps the reusable courier client independent from the centralized order-tracking backend.

The existing repository was intended to be reused for Project 2.

The planned GitHub repository name became:

```text
order-tracking-api-asher
```

The local remote URL was updated using:

```powershell
git remote set-url origin https://github.com/AsherMustafa7/order-tracking-api-asher.git
```

The local folder name did not need to change.

The second repository, `courier-client-asher`, would be created separately when starting Project 1.

Each repository will independently maintain:

```text
main
develop
feature/*
```

### Planned Project Order

1. Project 1 – Courier Integration Client, completing M1 through M10.
2. Project 2 – Unified Order Tracking API, completing M1 through M10.
3. Final verification, including tests, code quality, documentation and `v1.0.0` tags.

---

# Part 3 – Foundation: Introduction to APIs and HTTP

Before writing FastAPI code, we first study the concepts required to understand API communication.

The foundation includes:

| Concept | Meaning |
|---|---|
| API | How different software applications communicate |
| HTTP | Rules used for communication over the web |
| Client and Server | Who sends requests and who responds |
| Endpoint | A specific URL where an API provides functionality |
| Request and Response | How information travels between client and server |
| JSON | A common format for exchanging data |
| HTTP Methods | GET, POST, PUT and DELETE |
| Status Codes | How a server communicates success or failure |
| Headers | Additional information attached to requests and responses |
| Authentication | How an API verifies who is making a request |

Later topics include:

- Pydantic and data validation.
- Synchronous vs asynchronous programming.
- `async` and `await`.
- Exception handling.
- Dependency injection.
- Middleware.
- Webhooks.
- Retries and exponential backoff.
- Automated API testing.
- Docker.

---

# Lesson 1.1 – What Is an API?

## 1. Understanding the Term API

API stands for **Application Programming Interface**.

Breaking down the name:

- **Application:** A software program.
- **Programming:** Instructions written to perform operations.
- **Interface:** A way for two things to interact with each other.

An API is a mechanism that allows two software applications to communicate with each other.

To understand why APIs are necessary, consider a real-world example.

## 2. Restaurant Analogy

Imagine visiting a restaurant.

There are three participants:

1. Customer – You.
2. Waiter – Takes your order and communicates it.
3. Kitchen – Prepares your food.

You do not enter the kitchen and prepare your food yourself.

Instead:

1. You tell the waiter what you want.
2. The waiter communicates your order to the kitchen.
3. The kitchen prepares your food.
4. The waiter brings your food back.

An API works similarly.

| Restaurant | Software |
|---|---|
| Customer | Client application |
| Waiter | API |
| Kitchen | Server |
| Food order | API request |
| Prepared food | API response |

The API acts as an interface between applications.

**Important:** An API does not necessarily mean a website or a database. It is an interface or a defined way to interact with another software system.

## 3. Technical Example – E-commerce Application

Imagine developing an e-commerce application.

A customer clicks **Track My Order**.

The application needs to retrieve shipment information from a courier company.

The communication happens as follows:

```text
E-commerce Application
        |
        | Customer clicks Track My Order
        |
        v
    API Request
        |
        | Requests shipment information
        |
        v
Courier Company's Server
        |
        | Processes the request
        | Retrieves tracking information
        |
        v
    API Response
        |
        | Returns shipment status
        |
        v
E-commerce Application
        |
        v
     IN TRANSIT
```

Notice something important: the e-commerce application does not need to know how the courier company internally tracks its shipments.

It only needs to know:

- Where to send the request.
- What information to provide.
- What response to expect.

This is one of the biggest advantages of APIs.

## 4. Java Comparison – JDBC vs HTTP API

Consider a Java application communicating with MySQL using JDBC.

```java
Connection connection =
    DriverManager.getConnection(
        url,
        username,
        password
    );
```

Here:

- The Java application communicates with a database.
- JDBC provides an interface for that communication.
- MySQL executes the database operations.

Now imagine that the Java application needs to communicate with a completely different application running on another computer.

Instead of JDBC, it could communicate through an HTTP API.

| JDBC | HTTP API |
|---|---|
| Commonly used to communicate with databases | Used to communicate with software services |
| Uses database drivers | Uses HTTP communication |
| Executes SQL queries | Sends HTTP requests |
| Returns database results | Returns API responses |

They solve different communication problems, but both provide structured ways to interact with external systems.

## 5. Where APIs Are Used in Our Assignment

**Project 1 – Courier Integration Client**

Our Python application communicates with the FastShip courier API.

**Project 2 – Unified Order Tracking API**

Our FastAPI application provides an API that mobile applications and dashboards can communicate with.

Our backend also communicates with multiple courier services.

Therefore, we will learn both sides:

- How to consume an API.
- How to build an API.

## 6. Knowledge Check

The following questions were introduced to check understanding.

**Question 1. What is the primary purpose of an API?**

- To store information permanently.
- To allow software applications to communicate.
- To design user interfaces.
- To compile programming languages.

**Question 2. In the restaurant analogy, what represents the API?**

- Customer.
- Kitchen.
- Waiter.
- Food.

**Question 3. In Project 1, what will our Python application communicate with?**

- A MySQL database directly.
- The FastShip courier API.
- A React frontend.
- The operating system.

---

# Lesson 1.2 – Client vs Server

In Lesson 1.1, we understood what an API is and why applications need APIs.

Now we identify the two main participants in API communication.

## 1. What Is a Client?

A client is an application or program that requests a service or resource from another application.

In simpler words, the client is the one asking for something.

Examples:

- A web browser requesting a webpage.
- A mobile application requesting profile information.
- A Python program requesting shipment details from FastShip.
- A Java application requesting information from a backend.

### Example

Imagine writing this Python program:

```python
import requests

response = requests.get(
    "https://api.fastship.example/v1/shipments/FS123"
)
```

Our Python program is acting as a client.

Why?

Because it is requesting shipment information from another application.

## 2. What Is a Server?

A server is an application or system that receives requests, processes them, and sends responses back to clients.

For example, FastShip has a backend application that:

- Receives shipment requests.
- Checks whether the shipment exists.
- Retrieves shipment information.
- Sends the information back.

That backend application is the server.

**Important clarification:** A server does not necessarily mean a physical computer. It can refer to the software application handling requests or the machine running that software. The context determines which meaning is intended.

## 3. How Do Clients and Servers Communicate?

Consider this example:

```text
CLIENT
Python Application
Wants shipment information
        |
        | REQUEST
        | Please give me shipment FS123
        v
SERVER
FastShip Backend
Processes the request and retrieves shipment information
        |
        | RESPONSE
        | Here is the shipment information
        v
CLIENT
Receives and processes the response
        |
        v
IN_TRANSIT
```

This is called **Client-Server Architecture**.

The communication generally follows this sequence:

1. Client initiates a request.
2. Server receives the request.
3. Server processes it.
4. Server sends a response.
5. Client receives and uses the response.

This is the foundation of almost everything we will build.

## 4. Can Multiple Clients Communicate with One Server?

Absolutely.

Imagine FastShip has one backend server.

It can receive requests from:

- A Python application.
- A Java application.
- A mobile application.
- A React frontend.
- Another backend service.

All of them can communicate with the same server through its API.

The server does not necessarily care whether the request originated from Python, Java or React.

As long as the client follows the API's communication rules, the server can process its request.

This is one of the biggest advantages of APIs: different programming languages and platforms can communicate with one another.

## 5. Java Comparison

Consider a Java application using JDBC:

```java
Connection connection =
    DriverManager.getConnection(
        url,
        username,
        password
    );
```

Here:

- Java application acts as the client.
- MySQL Server acts as the database server.
- JDBC handles communication between them.

Now consider a different scenario.

You build a Spring Boot application and expose an API.

Another Python application sends a request to your Spring Boot application.

| Application | Role |
|---|---|
| Python application | Client |
| Spring Boot application | Server |
| Spring Boot API | Interface exposed by the server |

### An Application Can Be Both a Client and a Server

This is particularly important for Project 2.

Our FastAPI application will:

- Act as a **server** when React or a mobile application requests order information.
- Act as a **client** when it requests tracking information from FastShip or another courier.

The role depends on the communication taking place.

## 6. Knowledge Check

**Question 1. A Python program sends a request to FastShip to retrieve shipment information. Who is the client?**

- FastShip.
- Python application.
- Database.
- Internet.

**Question 2. What does a server primarily do?**

- Only sends requests.
- Only stores files.
- Receives, processes and responds to requests.
- Creates frontend designs.

**Question 3. Can one application act as both a client and a server?**

- Never.
- Yes, depending on the communication.
- Only in Java.
- Only if it uses MySQL.

**Question 4. Your React frontend requests order information from your FastAPI backend. What is the role of FastAPI?**

- Client.
- Server.
- Database.
- Browser.

---

# Lesson 1.3 – How Applications Communicate Over the Internet

After understanding clients and servers, the next question is:

When our Python application requests shipment details from FastShip, how does our computer know where FastShip's server is, and how does the request reach the correct application?

To answer this, we need five networking concepts:

1. IP Address.
2. Port.
3. Domain Name.
4. DNS.
5. URL.

## 1. Understanding the Problem

Imagine developing a Python application on your laptop.

You want to retrieve shipment information from FastShip, whose backend is running on another computer somewhere in the world.

Our application knows the API URL:

```text
https://api.fastship.example/v1/shipments/FS123
```

But we need to understand:

- Where is this server physically or logically located?
- How does our laptop find it?
- How does our request reach the correct application on that server?
- How does the server know which resource we are requesting?

These questions lead us to the networking concepts below.

## 2. What Is an IP Address?

IP stands for **Internet Protocol**.

An IP address is a numerical address assigned to a network interface, which helps identify where data should be sent across an IP network.

Think of it like a postal address.

If you want to send a letter to someone, you need their address so the postal system knows where to deliver it.

Similarly, when our Python application wants to communicate with a remote server, it needs to send data to the appropriate IP address.

### IPv4

IPv4 addresses look like this:

```text
192.168.1.10
```

They consist of four numerical sections separated by dots.

Each section can range from 0 to 255.

Another example:

```text
142.250.183.14
```

### IPv6

IPv6 was introduced to provide a much larger address space.

It looks different:

```text
2001:4860:4860::8888
```

We do not need to memorise IPv6 syntax right now. We only need to understand that IPv4 and IPv6 are two versions of the Internet Protocol.

| Feature | IPv4 | IPv6 |
|---|---|---|
| Address size | 32-bit | 128-bit |
| Example | `192.168.1.10` | `2001:4860::8888` |

**Important:** An IP address identifies a network interface, not necessarily a specific application. That is where ports come in.

## 3. What Is a Port?

Imagine your computer is running three different applications:

- A web server.
- A database server.
- Another backend service.

All three applications might be running on the same computer.

If a request reaches that computer, how does the operating system know which application should receive it?

The answer is **port numbers**.

A port identifies a communication endpoint associated with an application or service on a machine.

Think of:

- IP address as the building address.
- Port numbers as different doors or departments inside that building.

### Common Ports

| Port | Common Use |
|---:|---|
| 80 | HTTP |
| 443 | HTTPS |
| 3306 | MySQL |
| 5432 | PostgreSQL |
| 8000 | Common development server port |
| 8080 | Common alternative HTTP server port |

These are conventional ports, not strict requirements. Applications can be configured to use different ports.

### Java Comparison – Tomcat

Remember when we worked with Tomcat?

We accessed our Java web application using something like:

```text
http://localhost:8080/greeting
```

Here:

- `localhost` means our own computer.
- `8080` is the port.
- `/greeting` is the resource path.

Tomcat was listening for incoming requests on that port.

This is the same basic networking concept we will use with FastAPI.

For example, a FastAPI development server commonly runs at:

```text
http://127.0.0.1:8000
```

Our computer receives the request, and the operating system directs it to the application listening on port 8000.

### IP Address and Port Together

Consider:

```text
127.0.0.1:8000
```

- `127.0.0.1` identifies the loopback network interface.
- `8000` identifies the port.

Together, they tell the computer where to direct the connection.

## 4. What Is a Domain Name?

Imagine having to memorise the IP address of every website you visit.

That would be inconvenient.

Instead, we use domain names.

Examples:

```text
google.com
github.com
openai.com
```

A domain name is a human-readable name associated with internet resources.

For example:

```text
google.com
```

is easier to remember than:

```text
142.250.183.14
```

But how does our computer convert a domain name into an IP address?

That is where DNS comes in.

## 5. What Is DNS?

DNS stands for **Domain Name System**.

Its primary job is to resolve domain names into IP addresses.

In simpler terms, DNS acts like the internet's phonebook.

Imagine calling someone:

1. Search for their name in your contacts.
2. Find their phone number.
3. Make the call.

DNS works similarly.

### DNS Resolution Process

1. You enter `example.com` into your browser.
2. Your computer checks whether it already knows the IP address from its cache.
3. If necessary, it asks a DNS resolver to find the address.
4. DNS resolution eventually returns an IP address.
5. Your computer can now establish a connection to the server.

A small technical detail: DNS resolution can involve several stages, including recursive resolvers and authoritative DNS servers. Those details can be explored separately.

**Remember:** DNS resolves names; it does not itself transfer your webpage or API response.

## 6. What Is a URL?

URL stands for **Uniform Resource Locator**.

A URL identifies the location of a resource and how to access it.

Consider:

```text
https://api.fastship.example:443/v1/shipments?status=IN_TRANSIT
```

### Anatomy of a URL

| Component | Example | Meaning |
|---|---|---|
| Scheme | `https://` | Communication scheme |
| Hostname | `api.fastship.example` | Host we want to communicate with |
| Port | `443` | Port to connect to |
| Path | `/v1/shipments` | Resource or API route |
| Query parameter | `status=IN_TRANSIT` | Additional parameter sent to the server |

### A. Protocol / Scheme

```text
https://
```

It tells the client which communication scheme to use.

- `http` – Hypertext Transfer Protocol.
- `https` – HTTP secured using TLS.

### B. Hostname

```text
api.fastship.example
```

This identifies the host we want to communicate with.

DNS can resolve this hostname into an IP address.

### C. Port

```text
:443
```

Specifies the port to connect to.

For HTTPS, port 443 is the default, so it can normally be omitted from the URL.

### D. Path

```text
/v1/shipments
```

Identifies the resource or API route being requested.

Here:

- `v1` indicates API version 1.
- `shipments` identifies the shipment resource.

### E. Query Parameters

```text
?status=IN_TRANSIT
```

These provide additional parameters to the server.

Here, we are asking for shipments whose status is `IN_TRANSIT`.

## 7. Follow-up Question – Why Is Port 443 Usually Omitted?

Consider this URL:

```text
https://resume-validator-web.onrender.com/
```

There is no `:443` visible.

How does the browser know which port to use?

The answer is that HTTPS has a standard default port: **443**.

When the browser encounters:

```text
https://example.com
```

It automatically interprets the destination as:

```text
https://example.com:443
```

Similarly, HTTP has a standard default port of 80.

| Protocol | Default Port |
|---|---:|
| HTTP | 80 |
| HTTPS | 443 |

This is a convention defined by the URL and HTTP specifications, not something the browser discovers from the server.

### Does That Mean the Application Runs on Port 443?

Not necessarily.

Consider the Render application.

```text
Browser
   |
   | HTTPS connection on port 443
   v
Render Infrastructure
   |
   | Handles HTTPS and TLS
   | Routes incoming requests
   v
Internal Application Process
   |
   | May listen on another port
   v
Application
```

For example, an application might internally listen on port 10000, while Render accepts external HTTPS traffic on port 443.

This can be achieved using a **reverse proxy**.

Therefore:

- Port 443: External HTTPS connection.
- Internal application port: Where the application process receives forwarded traffic.

They do not necessarily have to be the same.

### Does DNS Also Provide the Port Number?

Normally, no.

DNS primarily helps resolve a domain name into an IP address.

For example:

```text
resume-validator-web.onrender.com
              |
              | DNS lookup
              v
          IP address
```

DNS does not normally tell the browser which port to use for a regular HTTP or HTTPS URL.

Instead, the browser determines the port from the URL scheme.

### Complete Process When Visiting the Render Application

1. Browser reads the URL:

   ```text
   https://resume-validator-web.onrender.com
   ```

2. Browser determines the default port:

   ```text
   HTTPS = 443
   ```

3. DNS resolves the hostname and obtains an IP address.

4. Browser establishes a connection to the resolved IP address on port 443.

5. HTTPS communication begins, including TLS negotiation.

One technical exception worth knowing: DNS has records called SRV records that can specify ports for certain services and protocols. However, ordinary browser navigation using HTTP and HTTPS URLs does not normally use DNS SRV records to determine the port.

### What If We Want to Use a Different Port?

We can explicitly specify one.

```text
http://localhost:8000
```

Here, port 8000 is explicitly specified.

Another example:

```text
https://example.com:8443
```

Here, the browser uses port 8443 instead of the default 443.

An explicitly specified port overrides the default.

### Understanding Check

Suppose we enter:

```text
https://myapplication.com:8443/users
```

Which port will the browser attempt to connect to?

- 443, because HTTPS always uses 443.
- 8443, because the URL explicitly specifies it.
- 80, because it is a website.
- DNS will decide the port.

## 8. Putting Everything Together

Imagine our Python application wants to retrieve shipment information.

It sends a request to:

```text
https://api.fastship.example/v1/shipments/FS123
```

What happens behind the scenes?

1. **Python application creates the URL**

   It knows the hostname and the resource it wants.

2. **DNS resolution**

   The hostname is resolved to an IP address.

3. **Connection establishment**

   The computer connects to the server using its IP address and the appropriate port.

   With HTTPS, a TLS handshake also takes place.

4. **HTTP request**

   The Python application sends an HTTP request containing the relevant method, path, headers and possibly a body.

5. **Server processes the request**

   The server identifies the requested endpoint and performs the required operation.

6. **HTTP response**

   The server sends a response containing a status code, headers and potentially a response body.

This is the foundation of API communication.

**Assignment note:** The workbook uses `https://api.fastship.example/v1` as an illustrative API base URL. It is an example API contract, not a real courier service that we can contact.

## 9. Knowledge Check

**Question 1. What is the primary purpose of an IP address?**

- Identify a network interface/address for communication.
- Identify a Python function.
- Store website information.
- Identify a database table.

**Question 2. Two applications are running on the same computer. What helps the operating system direct network traffic to the correct application?**

- Domain name.
- Port number.
- JSON.
- DNS.

**Question 3. What is DNS responsible for?**

- Encrypting HTTP requests.
- Creating API endpoints.
- Resolving domain names into IP addresses.
- Running Python programs.

**Question 4. In `http://localhost:8080/greeting`, what is 8080?**

- IP address.
- Domain name.
- Port number.
- Query parameter.

**Question 5. In `/shipments?status=IN_TRANSIT`, what is `status=IN_TRANSIT`?**

- Protocol.
- Query parameter.
- Port.
- IP address.

---

# Lesson 1.4 – HTTP and HTTPS

After understanding how computers find each other using IP addresses, ports, DNS and URLs, the next question is:

Once our Python application finds the server, how does it actually communicate with it?

That is where HTTP comes in.

## 1. What Is HTTP?

HTTP stands for **Hypertext Transfer Protocol**.

Breaking down the name:

- **Hypertext:** Text containing links to other resources.
- **Transfer:** Moving information from one place to another.
- **Protocol:** A set of rules that two systems follow when communicating.

In simple terms, HTTP is a set of communication rules that allows a client and server to exchange information.

Remember:

- Our Python application acts as the client.
- FastShip acts as the server.
- HTTP defines how these two applications communicate.

For example, our Python application might send:

```http
GET /v1/shipments/FS123 HTTP/1.1
Host: api.fastship.example
```

The FastShip server might respond:

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
    "awb": "FS123",
    "status": "IN_TRANSIT"
}
```

We will study every component of this syntax in the next lesson.

For now, understand that HTTP defines the structure and rules of requests and responses.

## 2. Why Do We Need HTTP?

Imagine there were no standardised communication protocol.

A Python application might send information in one format, while a Java application expects another format.

Neither application would know how to interpret the other's communication.

HTTP solves this problem by establishing common rules.

Any programming language can communicate using HTTP, provided it follows those rules.

For example:

- Python can send HTTP requests.
- Java can send HTTP requests.
- JavaScript can send HTTP requests.
- C# can send HTTP requests.

The server does not need to be written in the same programming language as the client.

This is why HTTP is so important in backend development.

## 3. What Is HTTPS?

HTTPS stands for **Hypertext Transfer Protocol Secure**.

It is HTTP communication secured using **TLS (Transport Layer Security)**.

Let's understand the problem HTTPS solves.

Suppose our Python application sends this information to FastShip:

```json
{
    "customer": "Asher",
    "phone": "9876543210",
    "address": "Chennai"
}
```

What if someone intercepts the communication while the information is travelling over the network?

With ordinary HTTP, the communication is not encrypted by HTTP itself.

HTTPS protects the communication by encrypting it using TLS.

| HTTP | HTTPS |
|---|---|
| HTTP alone does not encrypt data in transit | TLS protects data in transit |
| No transport encryption provided by HTTP itself | Encrypted communication using TLS |

### What Does TLS Provide?

TLS primarily provides three security properties:

1. **Confidentiality:** Prevents outsiders from reading the communication.
2. **Integrity:** Helps detect whether data was modified during transmission.
3. **Authentication:** Helps the client verify the server's identity using its digital certificate.

For example, when visiting:

```text
https://github.com
```

The browser establishes a secure TLS connection before exchanging normal HTTP application data.

This is why we see the lock icon in the browser's address bar.

**Important:** HTTPS protects data in transit. It does not automatically make an application secure against every possible attack.

## 4. How Does HTTPS Actually Work?

If HTTPS encrypts information, how do the client and server agree on how to encrypt it?

That is where the **TLS handshake** comes in.

A simplified version of the process:

### Step 1 – Client Hello

The client initiates TLS negotiation and shares supported cryptographic options.

### Step 2 – Server Hello

The server selects the cryptographic options and provides its certificate.

### Step 3 – Certificate Verification

The client verifies that the server's certificate is valid and matches the hostname.

### Step 4 – Secure Key Establishment

Both sides establish shared cryptographic keys using the TLS handshake.

### Step 5 – Encrypted Communication

They can now exchange HTTP requests and responses through the secure connection.

The overall process:

```text
Client (Browser / Python Application)
                 |
                 | Client Hello
                 v
             TLS Server
                 |
                 | Server Hello + Certificate
                 v
         Certificate Verification
                 |
                 v
        Secure Key Establishment
                 |
                 v
        Encrypted Communication
```

This is a simplified explanation of a modern TLS handshake. The exact messages and steps depend on the TLS version.

We do not need to implement TLS ourselves. Libraries such as Python's `requests` handle it for us.

For example:

```python
import requests

response = requests.get(
    "https://example.com",
    timeout=5
)
```

Because we are using HTTPS, the library handles the TLS connection and certificate verification automatically by default.

## 5. HTTP vs HTTPS

| Feature | HTTP | HTTPS |
|---|---|---|
| Full form | Hypertext Transfer Protocol | HTTP Secure |
| Encryption | No encryption by HTTP itself | TLS encryption |
| Security | No built-in transport security | Protects data in transit |
| Default port | 80 | 443 |
| Certificate | Not required for HTTP | Server certificate used for TLS |
| Usage | Non-secure communication | Secure web communication |

Remember the previous discussion about ports:

```text
http://example.com
```

Uses port 80 by default.

```text
https://example.com
```

Uses port 443 by default.

The protocol determines the default port.

## 6. Important HTTP Concept – Statelessness

HTTP is described as a **stateless protocol**.

What does that mean?

It means that each HTTP request is treated independently at the protocol level.

The server does not automatically remember previous requests just because the same client made them.

Consider this example.

### Request 1

```http
GET /users/101
```

The server responds with user information.

### Request 2

```http
GET /users/102
```

The server does not automatically know that the same client previously requested user 101.

Each request contains the information needed for the server to process it.

### How Do Applications Maintain Login Sessions?

Applications use additional mechanisms such as:

- Cookies.
- Session IDs.
- Authentication tokens.
- JWT (JSON Web Tokens).

We will explore authentication and headers later.

### Java Comparison

Think about a Java application communicating with a Spring Boot backend.

If we send two independent HTTP requests, the backend does not automatically retain arbitrary information from the first request for the second.

We can maintain state through sessions, cookies or tokens, but that requires additional mechanisms.

That is the idea behind HTTP statelessness.

## 7. How Does This Relate to Our Two Projects?

### Project 1 – Courier Integration Client

Our Python application will use HTTPS to communicate securely with FastShip.

We will use the `requests` library to:

- Send HTTP requests.
- Receive HTTP responses.
- Handle status codes.
- Handle connection failures.

### Project 2 – Unified Order Tracking API

Our FastAPI application will expose HTTP endpoints.

For example:

```http
GET /orders/ORD-1001
POST /orders
GET /orders/ORD-1001/tracking
```

A React frontend or mobile application can communicate with our FastAPI server using HTTP or HTTPS.

The same protocol is used for both consuming APIs and building APIs.

## 8. Knowledge Check

**Question 1. What is HTTP?**

- A programming language.
- A communication protocol.
- A database.
- An operating system.

**Question 2. What is the primary purpose of HTTPS?**

- Make websites load faster.
- Encrypt communication using TLS.
- Store passwords in databases.
- Replace DNS.

**Question 3. Which security property helps prevent outsiders from reading transmitted information?**

- Confidentiality.
- Pagination.
- Statelessness.
- Routing.

**Question 4. What does HTTP statelessness mean?**

- HTTP cannot remember URLs.
- Every request is automatically encrypted.
- Requests are independent at the protocol level.
- Servers cannot store information.

**Question 5. Which default port is used by HTTPS?**

- 80.
- 8080.
- 3306.
- 443.

---

# Part 4 – Follow-up: Understanding TLS Certificates

After understanding HTTP, HTTPS and the TLS handshake, we explored an important question:

**If the TLS handshake happens for each client, does one server need multiple certificates, one for every client?**

The answer is no.

A server does not normally have a separate certificate for every client.

## 1. Who Owns the TLS Certificate?

A TLS certificate primarily identifies the server, not the client.

Imagine FastShip has one server with the domain:

```text
api.fastship.com
```

FastShip obtains a TLS certificate for that domain.

Now imagine three clients connect to it:

```text
                 FastShip Server
              Certificate: api.fastship.com
                       |
          Same certificate presented
                to all clients
             /         |         \
            /          |          \
       Client 1     Client 2     Client 3
       Python        Mobile      Browser
       Verified      Verified    Verified
```

All three clients can receive and verify the same server certificate.

The certificate essentially tells them:

"This server is authorised to represent the domain api.fastship.com."

The certificate contains the server's public key and identity information and is digitally signed by a trusted Certificate Authority (CA).

## 2. What Happens During Each TLS Handshake?

Imagine 100 different clients connect to FastShip.

Each client establishes its own secure connection with the server.

During a full TLS handshake:

1. Client initiates the handshake.
2. Server presents its certificate.
3. Client verifies the certificate.
4. They establish shared cryptographic session keys.
5. Secure communication begins.

The important distinction:

**The certificate can be the same, but the cryptographic session keys are different for different connections.**

| Client | Server Certificate | Session Keys |
|---|---|---|
| Python application | Same certificate | Keys A |
| Mobile application | Same certificate | Keys B |
| Browser | Same certificate | Keys C |

The session keys protect the actual communication.

One additional detail: TLS session resumption allows clients and servers to resume previously established security parameters without performing the entire full handshake again.

## 3. Does the Client Ever Need a Certificate?

Yes. There is an advanced concept called **Mutual TLS (mTLS)**.

### Normal TLS

- Server presents its certificate.
- Client verifies the server's identity.

### Mutual TLS

- Server presents its certificate.
- Client verifies the server.
- Client also presents its own certificate.
- Server verifies the client's identity.

| Normal TLS | Mutual TLS |
|---|---|
| Server authenticates itself to the client | Both sides authenticate themselves to each other |
| Client verifies server certificate | Server and client verify certificates |

mTLS is useful in environments where services must authenticate one another, such as enterprise systems and microservice architectures.

## 4. Connection to Project 1

Imagine our Python application communicates with FastShip:

```python
import requests

response = requests.get(
    "https://api.fastship.com/v1/shipments/FS123",
    timeout=5
)
```

By default, `requests`:

- Establishes an HTTPS connection.
- Verifies FastShip's server certificate.
- Uses TLS to encrypt communication.
- Does not require our Python application to have its own client certificate.

If FastShip required mTLS, we would need to configure a client certificate as well.

## 5. Understanding Check

Suppose 500 different Python applications connect to the same FastShip server.

Which statement is correct?

- The server needs 500 different TLS certificates, one for each client.
- All clients can verify the same server certificate, while having independent session keys.
- Only the first client needs a TLS handshake.
- TLS certificates contain the session keys for all clients.

### Important Distinctions

| Term | Purpose |
|---|---|
| Certificate | Establishes server identity |
| Public/private keys | Used in cryptographic authentication and key-establishment processes |
| Session keys | Encrypt and protect the actual communication |

---

# Lesson 1.5 – HTTP Requests and Responses

We now understand networking concepts and how HTTP works.

The next question is:

**What actually travels between the client and server?**

This lesson breaks down HTTP requests and responses.

It is especially important because our first project milestone requires working with HTTP requests, status codes, headers and JSON using Python's `requests` library.

## 1. What Is an HTTP Request?

An HTTP request is a message sent by a client to a server asking it to perform an operation or provide some information.

Imagine using our courier application and wanting to track a shipment.

Our Python application sends:

```http
GET /v1/shipments/FS123 HTTP/1.1
Host: api.fastship.example
```

This is an HTTP request.

It tells the server:

- I want to retrieve shipment information.
- The resource I am interested in is `/v1/shipments/FS123`.
- I am communicating using HTTP/1.1.

An HTTP request generally consists of four important components:

1. Request Method.
2. URL.
3. Headers.
4. Body (optional).

## 2. Components of an HTTP Request

### A. Request Method

The HTTP method tells the server what operation the client wants to perform.

Think about a database.

We might:

- Retrieve a record.
- Insert a record.
- Update a record.
- Delete a record.

HTTP methods communicate similar intentions when interacting with API resources.

| Method | Purpose | Example |
|---|---|---|
| GET | Retrieve information | Get shipment details |
| POST | Submit data / create a resource | Create a shipment |
| PUT | Replace or update a resource | Update shipment address |
| PATCH | Partially update a resource | Update only the phone number |
| DELETE | Delete a resource | Cancel a shipment |

### Examples from Project 1

Retrieve shipment details:

```http
GET /v1/shipments/FS123
```

Create a new shipment:

```http
POST /v1/shipments
```

Update the shipment address:

```http
PUT /v1/shipments/FS123/address
```

Cancel or delete the shipment, depending on the API's defined contract:

```http
DELETE /v1/shipments/FS123
```

**Java comparison:** Think of HTTP methods as expressing the operation we want to perform, similar to calling different methods in a Java service class.

However, HTTP methods are not Java methods. They are part of the HTTP protocol.

### B. URL

We already learned about URLs in Lesson 1.3.

Example:

```text
https://api.fastship.example/v1/shipments/FS123
```

The URL tells the client where the resource is located.

For APIs, the URL identifies the endpoint we are communicating with.

An **endpoint** is essentially a specific API address that accepts requests.

Examples:

```http
GET  /v1/shipments
POST /v1/shipments
GET  /v1/shipments/FS123
```

These are different endpoint operations.

### C. Headers

HTTP headers provide additional information about a request or response.

Imagine sending a parcel.

You have:

- The actual parcel.
- A label containing sender details.
- Delivery instructions.
- Other information about the parcel.

Headers are somewhat similar to those additional details.

Example:

```http
GET /v1/shipments/FS123 HTTP/1.1
Host: api.fastship.example
Authorization: Bearer YOUR_TOKEN
Accept: application/json
User-Agent: courier-client/0.1.0
```

Understanding the headers:

| Header | Purpose |
|---|---|
| Host | Identifies the target host |
| Authorization | Provides authentication credentials |
| Accept | Indicates the response media types the client accepts |
| User-Agent | Identifies the client software |

Another important header:

```http
Content-Type: application/json
```

This tells the server that the request body contains JSON data.

We will see this when sending POST requests.

#### Accept vs Content-Type

This distinction is important:

- **Accept:** What format do I want in the response?
- **Content-Type:** What format am I sending in the request body?

### D. Request Body

The request body contains the actual data being sent to the server.

Imagine creating a shipment.

We send:

```http
POST /v1/shipments HTTP/1.1
Host: api.fastship.example
Content-Type: application/json

{
    "order_id": "ORD-1001",
    "consignee": "Asha",
    "phone": "9876543210",
    "pincode": "600001",
    "weight_g": 750
}
```

Here, the JSON object is the request body.

We are providing information to the server so it can create a shipment.

A GET request generally does not need a body, whereas POST, PUT and PATCH commonly use one.

---

## 3. What Is an HTTP Response?

Imagine the server receives our request.

It processes the information and sends something back.

That message is called an **HTTP Response**.

An HTTP response generally consists of:

1. Status Code.
2. Response Headers.
3. Response Body (optional).

Example:

```http
HTTP/1.1 201 Created
Content-Type: application/json

{
    "awb": "FS123456789",
    "status": "CREATED",
    "eta": "2026-11-26"
}
```

The server is essentially telling us:

"Your shipment has been successfully created."

Let's understand its components.

### A. Status Code

A status code is a three-digit number that indicates the result of the server processing the request.

For example:

```http
HTTP/1.1 200 OK
```

Here:

- `200` is the status code.
- `OK` is its reason phrase.

HTTP status codes are divided into five categories.

| Category | Meaning | Description |
|---|---|---|
| 1xx | Informational | Request received; processing continues |
| 2xx | Success | Request successfully received, understood and handled |
| 3xx | Redirection | Further action is needed to complete the request |
| 4xx | Client Error | Request has a problem, such as invalid input or missing authorisation |
| 5xx | Server Error | Server failed to fulfil an apparently valid request |

### Important HTTP Status Codes

| Code | Meaning | Example |
|---:|---|---|
| 200 | OK | Shipment retrieved |
| 201 | Created | Shipment created |
| 204 | No Content | Successful cancellation, no response body |
| 400 | Bad Request | Invalid request data |
| 401 | Unauthorized | Missing or invalid authentication |
| 403 | Forbidden | Insufficient permission |
| 404 | Not Found | Shipment does not exist |
| 409 | Conflict | Shipment cannot be cancelled in its current state |
| 500 | Internal Server Error | Unexpected server failure |
| 503 | Service Unavailable | Server temporarily unavailable |

### Important Distinction – 401 vs 403

- **401:** Valid authentication is missing or was not accepted.
- **403:** The server understood who you are but refuses the operation.

We will use these status codes extensively in both projects.

### B. Response Headers

Just like requests, responses also contain headers.

Example:

```http
HTTP/1.1 200 OK
Content-Type: application/json
Content-Length: 58
Cache-Control: no-cache
```

These headers provide information about the response.

| Header | Purpose |
|---|---|
| Content-Type | Format of the response body |
| Content-Length | Size of the response body in bytes |
| Cache-Control | Instructions regarding caching |

Notice that `Content-Type` appears in both requests and responses.

It tells the receiving side how to interpret the body.

### C. Response Body

The response body contains the actual information returned by the server.

Example:

```json
{
    "awb": "FS123456789",
    "status": "IN_TRANSIT",
    "location": "Bengaluru Hub"
}
```

Our Python application can read this information and display it to the user.

The response body is optional.

For example, a successful HTTP `204 No Content` response has no response body.

---

## 4. Complete Request-Response Cycle

Let's put everything together using our courier application.

### Python Client – Request

```http
POST /v1/shipments
```

Headers:

```http
Authorization: Bearer token
Content-Type: application/json
```

Body:

```json
{
    "order_id": "ORD-1001",
    "consignee": "Asha",
    "weight_g": 750
}
```

The request travels to the FastShip server through HTTP communication.

### FastShip Server – Response

Status:

```http
201 Created
```

Header:

```http
Content-Type: application/json
```

Body:

```json
{
    "awb": "FS123456789",
    "status": "CREATED",
    "eta": "2026-11-26"
}
```

Our Python application receives the response and can display:

```text
Shipment Created
AWB: FS123456789
```

That is the complete request-response cycle.

---

# Part 5 – Practical Introduction to Python Requests

After understanding the HTTP concepts, we introduced the Python `requests` library.

In Java, we might use an HTTP client to send requests to a backend.

Python provides a popular library called `requests` that makes HTTP communication straightforward.

## 1. Installing Requests

We install the library using:

```powershell
uv add requests
```

## 2. Sending a GET Request

Our first practical example:

```python
import requests

response = requests.get(
    "https://httpbin.org/status/404",
    timeout=5
)

print(response.status_code)
print(response.ok)
```

### Expected Output

```text
404
False
```

### Understanding the Code

| Code | Meaning |
|---|---|
| `requests.get()` | Sends an HTTP GET request |
| URL | Specifies the destination |
| `timeout=5` | Limits how long the request can wait |
| `response` | Stores the HTTP response |
| `status_code` | Gives the HTTP status code |
| `ok` | Indicates whether the status is in the 200–399 range |

### Important: Understanding `response.ok`

`response.ok` does not mean that the server returned exactly status code 200.

For example:

- A 201 response returns `True`.
- A 200 response returns `True`.
- A 404 response returns `False`.

It indicates whether the status code is in the 200–399 range.

## 3. Sending Custom Headers

Another example:

```python
import requests

response = requests.get(
    "https://httpbin.org/headers",
    headers={
        "X-Client": "courier-sdk/0.1"
    },
    timeout=5
)

print(response.json()["headers"]["X-Client"])
```

### Output

```text
courier-sdk/0.1
```

Here:

- `headers` allows us to send custom HTTP headers.
- `response.json()` parses the JSON response into Python objects.
- We access the `headers` dictionary and retrieve our custom header.

## 4. Sending a JSON Body

Now let's send a POST request containing JSON data.

```python
import requests

response = requests.post(
    "https://httpbin.org/post",
    json={
        "awb": "AWB1"
    },
    timeout=5
)

print(response.json()["json"])
```

### Output

```text
{'awb': 'AWB1'}
```

Notice that we used `json=` instead of `data=`.

The `requests` library automatically:

1. Serialises the Python dictionary into JSON.
2. Sets the appropriate content type.
3. Sends the request body.

These three examples are directly aligned with the workbook's first practical milestone:

**M1 – Explore HTTP with plain Python Requests.**

---

## 5. An Important Industry Practice – Read the Response Before Trusting It

The workbook highlights an important principle:

> Read the response before trusting it: status first, then headers, then body. Always pass timeout.

Let's understand why.

Imagine our Python application requests a shipment.

The server returns:

```http
404 Not Found
```

If we immediately execute:

```python
shipment = response.json()
```

We might successfully parse an error response, but that does not mean we retrieved a shipment.

Instead, inspect the response in this order.

### Step 1 – Check the Status

```python
print(response.status_code)
```

### Step 2 – Inspect the Response Headers

```python
print(response.headers)
```

### Step 3 – Read the Response Body

```python
print(response.text)
```

### Always Specify a Timeout

```python
requests.get(url, timeout=5)
```

Without a timeout, our application could wait indefinitely for a response.

Later, we will learn proper exception handling and how to deal with timeouts.

---

# Part 6 – Knowledge Check: HTTP Requests and Responses

The following questions were introduced after the practical examples.

**Question 1. Which HTTP method would you use to retrieve shipment details?**

- POST.
- GET.
- DELETE.
- PATCH.

**Question 2. Which header indicates that the request body contains JSON?**

- Accept.
- Authorization.
- Content-Type.
- User-Agent.

**Question 3. What does HTTP status code 201 indicate?**

- Not Found.
- Created.
- Internal Server Error.
- Unauthorized.

**Question 4. What does HTTP status code 404 indicate?**

- Success.
- Forbidden.
- Not Found.
- Server Unavailable.

**Question 5. What does `response.json()` do in Python Requests?**

- Sends a JSON request.
- Converts the response JSON into Python objects.
- Checks the status code.
- Encrypts the response.

**Question 6. Why should we specify `timeout` in `requests.get()`?**

- To encrypt the request.
- To limit how long the request can wait.
- To change the server port.
- To change the HTTP method.

---

# Part 7 – Module Progress

The following table tracks the lessons covered in this learning session.

| Lesson | Topic | Status |
|---|---|---|
| 1.1 | Introduction to APIs | Covered |
| 1.2 | Client vs Server | Covered |
| 1.3 | IP Addresses, Ports, DNS and URLs | Covered |
| 1.4 | HTTP and HTTPS | Covered |
| 1.5 | HTTP Requests and Responses | Covered |
| 1.6 | JSON Fundamentals | Next |

The knowledge-check questions have been retained in the README as exercises. Their answers are not marked as submitted.

---

# Part 8 – What Comes Next?

## Lesson 1.6 – JSON Fundamentals

The next lesson will cover:

- What is JSON?
- Why do APIs commonly use JSON?
- JSON objects and arrays.
- JSON data types.
- JSON vs Python dictionaries.
- Serialization and deserialization.
- Working with JSON in Python.

This will be our final foundational lesson before beginning the first practical milestone.

After that, we will work with `httpbin.org` and experiment with actual HTTP requests ourselves.

## First Practical Milestone

**M1 – Explore HTTP with plain Python Requests**

This milestone will build upon the concepts covered in this module:

- HTTP methods.
- Requests and responses.
- Status codes.
- Headers.
- JSON.
- Python's `requests` library.

---

# Key Takeaways

By the end of this module, we have established the following foundational understanding:

1. **API** – An interface that allows software applications to communicate.
2. **Client** – The application that initiates a request.
3. **Server** – The application or system that receives, processes and responds to requests.
4. **IP Address** – Identifies a network interface for communication.
5. **Port** – Identifies a communication endpoint associated with a service.
6. **Domain Name** – A human-readable name associated with internet resources.
7. **DNS** – Resolves domain names into IP addresses.
8. **URL** – Identifies a resource and how to access it.
9. **HTTP** – Defines the communication rules for exchanging requests and responses.
10. **HTTPS** – Protects HTTP communication using TLS.
11. **TLS Certificate** – Helps establish the identity of the server.
12. **Session Keys** – Protect individual secure communication sessions.
13. **HTTP Request** – Contains a method, URL, headers and an optional body.
14. **HTTP Response** – Contains a status code, headers and an optional body.
15. **HTTP Status Codes** – Communicate the result of processing a request.
16. **Python Requests** – Provides a convenient way to send HTTP requests and process responses.

The most important overall idea is that our applications do not need to share the same programming language or internal implementation to communicate. They need to follow an agreed communication protocol and API contract.

This understanding will form the foundation for both the Courier Partner Integration Client and the Unified Order Tracking API.