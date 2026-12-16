# M1 – Explore HTTP with Plain Requests (Continued)

## 1. Understanding `json=` and `data=` in POST Requests

While experimenting with POST requests using Python's `requests` library, an interesting observation came up: what happens when we provide both `json=` and `data=` in the same request?

### Experiment 1: Using both `json=` and `data=`

```python
import requests

response = requests.post(
    "https://httpbin.org/post",
    json={
        "awb": "AWB1"
    },
    data={
        "awb": "AWB2"
    },
    timeout=5
)

print(response.json()["json"])
print(response.json()["data"])
```

**Observed output:**

```text
None
```

The JSON field was `None`, and the raw data field did not contain the expected JSON payload.

### Experiment 2: Using only `json=`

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
print(response.json()["data"])
```

**Observed output:**

```text
{'awb': 'AWB1'}
{"awb": "AWB1"}
```

This time, both fields contained information about the JSON request body.

### Experiment 3: Using only `data=`

```python
import requests

response = requests.post(
    "https://httpbin.org/post",
    data={
        "awb": "AWB2"
    },
    timeout=5
)

print(response.json()["json"])
print(response.json()["data"])
```

**Observed output:**

```text
None
```

The JSON field was again `None`.

### Why does this happen?

The important distinction is that `json=` and `data=` produce different request body formats.

**When using `json=`:**

- Requests serializes the Python dictionary into JSON.
- It sets the appropriate `Content-Type` header: `application/json`.
- The server recognizes the request body as JSON.

Conceptually, the outgoing request looks like:

```http
POST /post HTTP/1.1
Content-Type: application/json

{"awb": "AWB1"}
```

httpbin parses the JSON and returns information similar to:

```json
{
    "json": {
        "awb": "AWB1"
    },
    "data": "{\"awb\": \"AWB1\"}"
}
```

**When using `data=` with a dictionary:**

Requests normally encodes the dictionary as form data using `application/x-www-form-urlencoded`.

Conceptually, the request looks like:

```http
POST /post HTTP/1.1
Content-Type: application/x-www-form-urlencoded

awb=AWB2
```

httpbin recognizes this as form data rather than JSON.

Its response contains:

```json
{
    "form": {
        "awb": "AWB2"
    },
    "json": null,
    "data": ""
}
```

Therefore, to retrieve the value, we should use:

```python
print(response.json()["form"])
```

Output:

```text
{'awb': 'AWB2'}
```

**When both are supplied:**

When a non-empty `data=` value is supplied alongside `json=`, Requests uses the `data=` value to construct the request body. The JSON parameter is not used to construct that body.

Consequently, httpbin receives form data, not JSON.

### Comparison

| Arguments supplied | Request body format | httpbin response field |
|---|---|---|
| `json={"awb": "AWB1"}` | JSON | `json` |
| `data={"awb": "AWB2"}` | Form encoded | `form` |
| Both supplied | Form encoded (`data` takes precedence) | `form` |

**Important takeaway:** The server is not confused. It interprets the request according to the body format and headers it receives.

### Inspecting the actual outgoing request

Instead of guessing what the HTTP client sent, we can inspect the prepared request:

```python
print("Request headers:", response.request.headers)
print("Request body:", response.request.body)
```

This is a useful debugging technique when working with HTTP clients.

---

## 2. Serialization and Deserialization

The experiments above introduced an important concept: **serialization**.

Serialization means converting data structures in a program into a format suitable for storage or transmission.

For example, consider a Python dictionary:

```python
shipment = {
    "awb": "AWB1",
    "status": "IN_TRANSIT"
}
```

This dictionary exists as a Python object inside our application.

However, when communicating with another application over HTTP, we need a transferable representation that both applications understand.

We can convert the dictionary into JSON text:

```json
{
    "awb": "AWB1",
    "status": "IN_TRANSIT"
}
```

This conversion is called serialization.

The reverse operation is called deserialization.

### Serialization flow

```text
Python dictionary
       |
       | Serialization
       v
JSON string
       |
       | HTTP transmission
       v
Server receives JSON text
       |
       | Deserialization
       v
Server-side data structure
```

In other words:

- Serialization: Python object → JSON text.
- Deserialization: JSON text → Python object.

### 2.1 Serialization using Python's built-in `json` module

Python provides a built-in module called `json`.

We can use `json.dumps()` to serialize a Python object.

```python
import json

shipment = {
    "awb": "AWB1",
    "status": "IN_TRANSIT"
}

# Serialization
json_data = json.dumps(shipment)

print(json_data)
print(type(json_data))
```

**Output:**

```text
{"awb": "AWB1", "status": "IN_TRANSIT"}
<class 'str'>
```

Notice that `json.dumps()` converts the dictionary into a Python string containing JSON text.

### 2.2 Deserialization using `json.loads()`

We can reverse the process using `json.loads()`.

```python
# Deserialization
python_data = json.loads(json_data)

print(python_data)
print(type(python_data))
```

**Output:**

```text
{'awb': 'AWB1', 'status': 'IN_TRANSIT'}
<class 'dict'>
```

### Important methods

| Method | Operation | Return type in this example |
|---|---|---|
| `json.dumps()` | Python object → JSON string | `str` |
| `json.loads()` | JSON string → Python object | `dict` |

**Important distinction:** The `requests` library handles serialization automatically when we use `json=` in a request.

For example:

```python
requests.post(
    "https://httpbin.org/post",
    json={"awb": "AWB1"},
    timeout=5
)
```

We do not need to call `json.dumps()` ourselves.

---

## 3. Java Comparison – JSON Serialization

Since Java is familiar, the same concept can be understood through Jackson's `ObjectMapper`.

| Python | Java (Jackson) |
|---|---|
| `json.dumps(data)` | `objectMapper.writeValueAsString(data)` |
| `json.loads(json_string)` | `objectMapper.readValue(...)` |

Both approaches convert application objects into a transferable representation and back.

The underlying concept is the same, even though the libraries and syntax differ.

---

## 4. Final Practical Exercise – `m01_summary.py`

To bring together the concepts covered in M1, the following exercise combines:

- HTTP POST requests.
- Custom request headers.
- JSON request bodies.
- HTTP status codes.
- Request header inspection.
- Response header inspection.
- JSON response parsing.

Create a file named `m01_summary.py`.

```python
import requests

response = requests.post(
    "https://httpbin.org/post",
    headers={
        "X-Client": "courier-sdk/0.1"
    },
    json={
        "awb": "AWB1001",
        "status": "IN_TRANSIT",
        "weight": 2.5
    },
    timeout=5
)

# 1. Check status
print("Status:", response.status_code)

# 2. Inspect request headers
print("Request Content-Type:", response.request.headers["Content-Type"])

# 3. Inspect response headers
print("Response Content-Type:", response.headers["Content-Type"])

# 4. Read the JSON response body
print("Received JSON:", response.json()["json"])

# 5. Read the custom request header echoed by httpbin
print("Client:", response.json()["headers"]["X-Client"])
```

### What this exercise demonstrates

| Code | Purpose |
|---|---|
| `response.status_code` | Retrieves the HTTP status code. |
| `response.request.headers` | Inspects the headers sent by the client. |
| `response.headers` | Inspects the headers received from the server. |
| `response.json()` | Parses the JSON response body into Python objects. |
| `response.json()["headers"]["X-Client"]` | Retrieves the custom header echoed by httpbin. |

The expected status code for a successful request to this endpoint is `200`.

**Note:** This is the final M1 practical exercise. Its execution should be verified before treating the milestone as complete.

---

## 5. Understanding `response.json` vs `response.json()`

A question came up while examining JSON responses:

If JSON is supposed to be a string, why does this fail?

```python
print(response.json.upper())
```

And why does this also fail?

```python
print(response.json()["json"].upper())
```

The confusion comes from a small but important distinction:

**`response.json` and `response.json()` are not the same thing.**

| Expression | Meaning |
|---|---|
| `response.json` | A reference to a method attached to the response object. |
| `response.json()` | Calls that method and returns the parsed response body. |

### 5.1 What happens when we omit parentheses?

```python
print(response.json)
```

Output will look similar to:

```text
<bound method Response.json of <Response [200]>>
```

We are looking at the method itself, not the result of executing it.

A method is a function associated with an object.

### 5.2 What happens when we call the method?

```python
data = response.json()

print(type(data))
```

Output:

```text
<class 'dict'>
```

Why?

Because the response body contains JSON representing an object, and the Requests library parses it into a Python dictionary.

Therefore:

```python
response.json().upper()
```

also produces an error because dictionaries do not have an `.upper()` method.

And:

```python
response.json.upper()
```

produces an error because we are trying to call `.upper()` on a method object.

### 5.3 But why does `json.dumps()` return a string?

This is where the distinction becomes important.

```python
import json

shipment = {
    "awb": "AWB1"
}

json_data = json.dumps(shipment)

print(json_data)
print(type(json_data))
```

Output:

```text
{"awb": "AWB1"}
<class 'str'>
```

Here, `json.dumps()` returns a Python string containing JSON text.

Compare the two operations:

| Operation | What it returns |
|---|---|
| `json.dumps({"awb": "AWB1"})` | A JSON-formatted Python string |
| `response.json()` | A parsed Python object, such as a dictionary |

### 5.4 Does the server send JSON as a string?

Yes!

The server sends JSON text in the HTTP response body. The Requests library simply parses it when we call `.json()`.

We can inspect the original response body using:

```python
print(response.text)
```

Now compare:

```python
print(type(response.text))
# <class 'str'>

print(type(response.json()))
# <class 'dict'>
```

The distinction is:

- `response.text` gives us the response body as text.
- `response.json()` parses that text into Python objects.

**The server sends JSON text; Requests handles deserialization for us.**

---

## 6. Understanding `response.request`

Another important question was:

What exactly is `response.request`? Does the response object also contain the request?

Yes. The response object provides access to the prepared request associated with the response.

Consider:

```python
import requests

response = requests.get(
    "https://httpbin.org/headers",
    timeout=5
)
```

The Requests library performs several operations:

1. Creates and prepares an HTTP request.
2. Sends the request to the server.
3. Receives the server's HTTP response.
4. Constructs a Python `Response` object.
5. Associates the prepared request with that response object.

Conceptually:

```text
Your Python code
       |
       v
requests.get(url)
       |
       v
Requests library prepares the request
       |
       v
HTTP request sent to server
       |
       v
Server processes request
       |
       v
HTTP response received
       |
       v
Requests creates Response object
       |
       v
response variable refers to that object
```

The response object contains the server's response information and a reference to the associated prepared request.

### 6.1 Inspecting the associated request

```python
print(response.request)
```

This displays the associated `PreparedRequest` object.

We can inspect individual properties:

```python
print(response.request.method)
print(response.request.url)
print(response.request.headers)
print(response.request.body)
```

For the GET request above, the method would be:

```text
GET
```

And the URL would be:

```text
https://httpbin.org/headers
```

The other properties expose the request headers and body.

**Important:** `response.request` is the prepared request associated with the response. It is not a complete history of every network-level event or intermediate connection operation.

### 6.2 Why does `print(response)` only show `<Response [200]>`?

When printing the response object, we might see:

```text
<Response [200]>
```

This does not mean the request is missing.

Python objects can define how they should be represented when printed.

The Requests `Response` class provides a compact representation that displays the response status code.

It is essentially telling us:

"This is a Response object with status code 200."

It does not automatically print every attribute.

Compare:

```python
print(response)
print(response.status_code)
print(response.request)
print(response.headers)
```

Each expression accesses a different part of the object.

---

## 7. Where Does the `json()` Method Come From?

This led to a deeper object-oriented programming question:

- Who created the `response` object?
- Which class does it belong to?
- Where did the `json()` method come from?
- Did the server provide that method?
- Does it have something to do with `requests.get()` and `requests.post()`?

The answer connects HTTP communication with Python's object-oriented programming.

### 7.1 Who creates the response object?

Consider:

```python
import requests

response = requests.get(
    "https://httpbin.org/get",
    timeout=5
)
```

There are three important elements:

1. `requests` is an imported Python library.
2. `requests.get()` is a function provided by that library.
3. That function performs the HTTP communication and returns a `Response` object.

**The server does NOT create the Python Response object. The Requests library creates it.**

The server sends an HTTP response over the network containing information such as:

- Status code.
- Response headers.
- Response body.

The Requests library receives that information and constructs a Python object to represent it.

### 7.2 Which class does the response object belong to?

The Requests library has a class called `Response`.

Conceptually, imagine a simplified implementation like this:

```python
class Response:

    def __init__(self):
        self.status_code = None
        self.headers = {}
        self.text = ""

    def json(self):
        # Convert the response body from JSON
        # into a Python object
        pass
```

This is a simplified illustration, not the actual implementation.

Notice that `json()` is defined inside the `Response` class.

Therefore, objects created from this class have access to that method.

For example:

```python
response = requests.get("https://httpbin.org/get")

print(response.status_code)
print(response.json())
```

Here:

- `response.status_code` accesses an attribute.
- `response.json()` calls a method defined by the `Response` class.

### 7.3 How does `requests.get()` know to create a Response object?

This is the connection between the HTTP library and object creation.

Conceptually, the process looks like this:

```text
Your code
    |
    v
requests.get(url)
    |
    v
Requests library
    |
    | Sends HTTP request
    v
Server
    |
    | Returns HTTP response
    v
Requests library
    |
    | Receives status, headers and body
    v
Creates a Response object
    |
    v
response variable refers to that object
```

The actual Requests implementation is more involved, but this is the core idea.

### 7.4 Connecting this to Java

Consider a simple Java class:

```java
class Student {

    String name;

    Student(String name) {
        this.name = name;
    }

    void display() {
        System.out.println(name);
    }
}

public class Main {
    public static void main(String[] args) {

        Student student = new Student("Asher");

        student.display();
    }
}
```

Here:

- `Student` is a class.
- `student` is an object.
- `display()` is a method defined inside the class.

We can call `student.display()` because the object belongs to the `Student` class.

Now compare:

| Java | Python Requests |
|---|---|
| `Student` | `Response` |
| `student` | `response` |
| `display()` | `json()` |
| `new Student()` | Response object created internally by Requests |
| `student.display()` | `response.json()` |

One subtle difference is that Python does not require us to write `new` when creating an object.

### 7.5 Inspecting the actual class and method

We can verify where the object and its method come from.

```python
import requests

response = requests.get(
    "https://httpbin.org/get",
    timeout=5
)

print(type(response))
print(type(response).__name__)
print(response.json)
print(response.json())
```

Output will look similar to:

```text
<class 'requests.models.Response'>
Response
<bound method Response.json of <Response [200]>>
{'args': {}, 'headers': {...}, ...}
```

This tells us:

- The object's class is `requests.models.Response`.
- Its class name is `Response`.
- `response.json` refers to the method.
- `response.json()` executes the method.

We can also inspect the method's source code using Python's `inspect` module:

```python
import inspect

print(inspect.getsource(type(response).json))
```

This displays how the Requests library implements its `json()` method.

---

## 8. The Three Layers Behind `response.json()`

The entire explanation can be understood through three separate layers:

| Layer | Responsibility |
|---|---|
| HTTP protocol | Defines how clients and servers exchange requests and responses. |
| Requests library | Handles HTTP communication and represents the received response as a Python `Response` object. |
| Python OOP | Allows that object to expose attributes and methods such as `.status_code`, `.headers`, `.text`, and `.json()`. |

The server provides the data.

The Requests library provides the Python object and its methods.

Python's object-oriented programming allows us to access those methods through the object.

---

## 9. Will FastAPI Automatically Handle JSON Serialization and Deserialization?

A comparison came up with Spring Boot.

In Spring Boot, we used:

```java
@PostMapping("/students")
public Student createStudent(@RequestBody Student student) {
    return studentService.save(student);
}
```

We did not manually call:

```java
objectMapper.readValue(...);
```

Spring handled the conversion through its HTTP message converters, typically using Jackson.

FastAPI provides a similar experience through Pydantic models.

### 9.1 FastAPI example

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Shipment(BaseModel):
    awb: str
    status: str


@app.post("/shipments")
def create_shipment(shipment: Shipment):
    return shipment
```

Imagine a client sends this JSON:

```json
{
    "awb": "AWB1",
    "status": "IN_TRANSIT"
}
```

FastAPI automatically:

1. Reads the incoming JSON request body.
2. Parses the JSON.
3. Validates the fields against the `Shipment` model.
4. Creates a Python `Shipment` object.
5. Passes that object to the endpoint function.

When we return the Python object:

```python
return shipment
```

FastAPI automatically serializes it into a JSON response.

### 9.2 Spring Boot vs FastAPI

| Spring Boot | FastAPI |
|---|---|
| `@RequestBody` | Pydantic model parameter |
| Jackson | Pydantic / FastAPI |
| Java object | Python model |
| Automatic JSON deserialization | Automatic JSON deserialization |
| Automatic response conversion | Automatic response serialization |

We will study this properly when we reach Project 2, which introduces Pydantic request and response models.

---

## 10. Which Concepts Remain Important Later?

An important question was whether some of the concepts we are learning now will become unnecessary once we start using FastAPI.

The answer is that we should distinguish between:

1. Concepts that remain important, even when a framework handles the implementation.
2. Operations that become automated, so we rarely need to write them manually.

### 10.1 What we are learning now vs later

| What we're learning | How it appears later in FastAPI | Do we still need it? |
|---|---|---|
| HTTP methods (GET, POST, PUT, DELETE) | Used through route decorators | Absolutely |
| Status codes (200, 404, 500, etc.) | Returned through FastAPI | Absolutely |
| Request headers | Read through request/dependency mechanisms | Absolutely |
| Response headers | Set through response mechanisms | Absolutely |
| JSON format | Used for API communication | Absolutely |
| `json.dumps()` / `json.loads()` | Usually handled automatically | Understand, but rarely write manually |
| `requests.post(json=...)` | Used when calling external APIs | Yes, especially Project 1 |
| Manual JSON parsing in server code | Pydantic handles much of it | Usually unnecessary |
| `response.json()` | Used when reading JSON from external APIs | Yes |
| `response.request` | Useful for debugging outgoing requests | Occasionally |
| Timeouts | Configured on HTTP clients | Absolutely |
| Exception handling | Used for application and API errors | Absolutely |

### 10.2 Why understanding HTTP still matters

Imagine a FastAPI application receives a request and returns:

```http
HTTP/1.1 404 Not Found
Content-Type: application/json

{
    "detail": "Shipment not found"
}
```

Even though FastAPI generated this response automatically, we still need to understand:

- Why is the status code `404`?
- Why is the response body JSON?
- What does `Content-Type` mean?
- How does the client interpret this response?
- What happens if the client receives a `500`?

**The framework automates the mechanics, not the underlying concepts.**

Understanding the lower-level concepts will also make debugging FastAPI applications considerably easier.

---

## 11. Understanding the Two Projects in Our Learning Roadmap

The workbook introduces two projects that teach different aspects of API development.

### Project 1 – Courier Partner Integration Client

**Technology: Python `requests`**

Here, we build the HTTP client ourselves.

We will learn to:

- Construct HTTP requests.
- Send JSON and custom headers.
- Parse responses.
- Handle status codes and exceptions.
- Implement timeouts and retries.
- Build a reusable client library.

The concepts learned in M1 directly support this project.

### Project 2 – Unified Order Tracking API

**Technology: FastAPI + Pydantic**

Here, we build a backend server.

We will learn to:

- Define API endpoints.
- Validate incoming JSON automatically.
- Serialize response models.
- Implement authentication.
- Handle asynchronous requests.
- Build webhooks and middleware.

These projects complement each other.

The workbook also explains that Project 2 reuses concepts from Project 1, including:

- Error contracts.
- Timeout knowledge.
- Retry rules.
- Idempotency concepts.

The first project helps us understand how to consume APIs, while the second helps us understand how to build them.

---

## 12. M1 – Final Takeaways

By this stage, the following concepts have been explored:

### HTTP request bodies

- `json=` sends a JSON request body.
- `data=` with a dictionary normally sends form-encoded data.
- When both are supplied with non-empty `data=`, the `data=` body takes precedence.
- The server interprets the request based on its format and headers.

### Serialization

- Serialization converts application objects into a transferable representation.
- Deserialization converts that representation back into application objects.
- `json.dumps()` converts a Python object into a JSON string.
- `json.loads()` converts a JSON string into a Python object.
- Requests handles JSON serialization through `json=` and response parsing through `.json()`.

### Response objects

- The Requests library creates the Python `Response` object.
- The server does not create Python objects or provide Python methods.
- `response.json` refers to a method.
- `response.json()` calls the method and parses the response body.
- `response.text` provides the response body as text.
- `response.request` provides access to the associated prepared request.
- `print(response)` displays a compact representation, such as `<Response [200]>`.

### Framework automation

- Spring Boot uses Jackson and HTTP message converters for automatic JSON conversion.
- FastAPI uses Pydantic models for request validation and automatic serialization.
- Low-level HTTP knowledge remains essential even when frameworks automate the implementation.

### Final learning principle

Understanding what happens underneath a library or framework is just as important as knowing how to use it.

We should not simply accept that `response.json()` works. We should understand:

1. Which object we are working with.
2. Which class created that object.
3. Where its methods are defined.
4. What those methods actually do.
5. Which parts are handled automatically by the library.

---

## 13. M1 Completion Checklist

- [x] Understand the difference between JSON and form-encoded request bodies.
- [x] Experiment with `json=` and `data=`.
- [x] Understand why `data=` takes precedence when both parameters are supplied with non-empty data.
- [x] Understand serialization and deserialization.
- [x] Explore `json.dumps()` and `json.loads()`.
- [x] Understand the difference between `response.json` and `response.json()`.
- [x] Understand `response.text` versus `response.json()`.
- [x] Understand `response.request` and the prepared request.
- [x] Understand how the Requests library creates a `Response` object.
- [x] Connect Python methods and objects to Java OOP concepts.
- [x] Understand how FastAPI and Pydantic automate JSON conversion.
- [ ] Run and verify `m01_summary.py`.
- [ ] Organize and review the M1 files.
- [ ] Commit and push `feature/m01-explore-http`.

**Next milestone:** M2 – Authenticated Session Client.

M1 establishes the foundation for understanding HTTP communication and using Python's Requests library before moving into authenticated API integrations.