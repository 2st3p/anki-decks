# Deck Quality Audit

## 01 Computing Mental Models (CS50)
- Total cards: 148
- short_back: 4
- back_no_punct: 4
- back_lowercase: 19
- html_entities: 8
- samples:
  - short_back: In https://www.example.com/folder/file.html, what is example.com? || It is the domain name.
  - short_back: What is the tag for a paragraph? || <p>...</p>.
  - short_back: What does CSS stand for? || Cascading Style Sheets.

## 02 Programming Fundamentals
- Total cards: 144
- empty_back: 1
- short_back: 6
- back_no_punct: 16
- front_lowercase: 6
- back_lowercase: 10
- samples:
  - short_back: Insertion sort || unsorted Array
  - empty_back: The divide portion of merge sort || 
  - short_back: The divide portion of merge sort || 

## 03 JavaScript/TypeScript Core
- Total cards: 966
- empty_back: 5
- short_back: 319
- back_no_punct: 677
- front_no_qmark: 1
- front_lowercase: 614
- back_lowercase: 316
- html_entities: 125
- samples:
  - short_back: <center><table><tbody><tr><td><div class="highlight" style="background: #f8f8f8"><pre style="line-height: 125%"><span style="color: #008000; font-weight: bold">let</span> num <span style="color: #666666">=</span> <span style="color: #666666">5</span>;
console.log(num);
</pre></div>
</td></tr></tbody></table></center><br> || 5
  - short_back: <center><table><tbody><tr><td><div class="highlight" style="background: #f8f8f8"><pre style="line-height: 125%"><span style="color: #008000; font-weight: bold">let</span> num <span style="color: #666666">=</span> <span style="color: #666666">5</span>;<br><span style="color: #008000; font-weight: bold">let</span> string <span style="color: #666666">=</span> <span style="color: #BA2121">"hello"</span>;<br>console.log(num <span style="color: #666666">/</span> string);<br></pre></div></td></tr></tbody></table></center><br> || NaN
  - short_back: <center><table><tbody><tr><td><div class="highlight" style="background: #f8f8f8"><pre style="line-height: 125%"><span style="color: #008000; font-weight: bold">let</span> num <span style="color: #666666">=</span> <span style="color: #666666">5</span>;
<span style="color: #008000; font-weight: bold">let</span> string <span style="color: #666666">=</span> <span style="color: #BA2121">'hello'</span>;
console.log(num <span style="color: #666666">/</span> string <span style="color: #666666">+</span> <span style="color: #666666">7</span>);
</pre></div>
</td></tr></tbody></table></center><br> || NaN

## 04 Python Core
- Total cards: 179
- short_back: 37
- back_no_punct: 79
- front_no_qmark: 14
- front_lowercase: 15
- back_lowercase: 97
- html_entities: 1
- samples:
  - short_back: How do you find the symmetric difference between two sets? || result_set = set1 ^ set2
  - short_back: find the longest string in a list of strings || len as key argument
  - short_back: optimally check if a value is in a range (Lo_b,Hi_b) || an interval comparison

## 05 Tooling Basics
- Total cards: 324
- short_back: 33
- back_no_punct: 128
- front_no_qmark: 11
- front_lowercase: 137
- back_lowercase: 135
- html_entities: 6
- samples:
  - short_back: create a new library || cargo
  - short_back: convert a batch of powerpoints to pdf || libreoffice
  - short_back: redirect standard output and standard error to the same file || ls

## 06 Discrete Math + Logic
- Total cards: 10
- back_no_punct: 1
- back_lowercase: 1

## 08 Algorithms
- Total cards: 24
- short_back: 2
- back_no_punct: 15
- back_lowercase: 12
- html_entities: 6
- samples:
  - short_back: What is the divide portion of the Bottom up Heapsort? || Heapsort(Array) {
  - short_back: What is the Algorithm for the Divide poriton of the Merge Sort? || merge_sort(array)

## 14 Databases
- Total cards: 43
- short_back: 3
- back_no_punct: 5
- front_lowercase: 5
- samples:
  - short_back: How do you query data in columns <b>c1</b>, <b>c2</b> from a table <b>t1</b>? || SELECT c1, c2 FROM t1;
  - short_back: How do you query all rows and columns from a table? || SELECT * FROM t;
  - short_back: The GROUP BY clause can come after the {{c1::FROM}} or {{c1::WHERE}} clause but must come before any {{c1::ORDER BY}} or {{c1::LIMIT}} clause. || 

## 42 ML Foundations
- Total cards: 13

## 99 External - N&T
- Total cards: 143
- short_back: 5
- front_no_qmark: 11
- front_lowercase: 1
- back_lowercase: 4
- samples:
  - short_back: Which unsupervised algorithm groups points by minimizing within‑cluster sum of squares? || **K‑means** clustering.
  - short_back: Transformers rely on which mechanism to capture token relationships? || **Self‑attention**.
  - short_back: Learning‑to‑Rank algorithms fall into three categories: pointwise, pairwise, and ____. || **Listwise**.

## 99 Optional - Rust
- Total cards: 61
- short_back: 10
- back_no_punct: 16
- front_lowercase: 8
- back_lowercase: 18
- html_entities: 6
- samples:
  - short_back: What is Rust's two primitive compound types? || Tuples and arrays.
  - short_back: execute an expression by pattern matching an enum object || a match expression
  - short_back: pattern match a single conditional without using <b>match</b> || an if let expression

## Automation 201
- Total cards: 78
- short_back: 20
- front_lowercase: 15
- samples:
  - short_back: {{c1::Idempotency}} means repeated execution has the same effect. || 
  - short_back: A {{c1::webhook}} is an HTTP callback on events. || 
  - short_back: Use {{c1::signatures}} to verify webhook authenticity. || 

## Backend Web 201
- Total cards: 78
- short_back: 17
- front_lowercase: 16
- samples:
  - short_back: {{c1::Authentication}} verifies identity; {{c2::authorization}} checks permissions. || 
  - short_back: {{c1::RBAC}} uses roles; {{c2::ABAC}} uses attributes. || 
  - short_back: {{c1::JWT}} is a signed token containing claims. || 

## Content Distribution 101
- Total cards: 65
- short_back: 14
- front_lowercase: 14
- samples:
  - short_back: {{c1::CDN}} caches content near users. || 
  - short_back: {{c1::Origin}} is the source server. || 
  - short_back: {{c1::TTL}} sets cache lifetime. || 

## Custom Study Session
- Total cards: 1

## Default
- Total cards: 25
- short_back: 2
- back_no_punct: 5
- front_lowercase: 1
- back_lowercase: 2
- samples:
  - short_back: How do we check a database design? || By using <b>.schema</b>.
  - short_back: How do we select all columns? || Using <b>*</b>.

## Messaging + Email 101
- Total cards: 66
- short_back: 14
- front_lowercase: 13
- samples:
  - short_back: {{c1::SMTP}} sends email; {{c2::IMAP}} reads email. || 
  - short_back: {{c1::POP3}} downloads email to the client. || 
  - short_back: {{c1::SPF}}, {{c2::DKIM}}, and {{c3::DMARC}} improve email authenticity. || 

## Payments 101
- Total cards: 69
- short_back: 15
- front_lowercase: 15
- samples:
  - short_back: {{c1::Authorization}} approves and holds funds; {{c2::capture}} moves funds. || 
  - short_back: {{c1::Settlement}} transfers funds to merchant. || 
  - short_back: {{c1::PCI DSS}} governs card data handling. || 

## Search 101 - IR Foundations
- Total cards: 186
- short_back: 42
- front_no_qmark: 4
- front_lowercase: 1
- samples:
  - short_back: Example: If 8 docs are retrieved and 5 are relevant, what is precision? || 5/8 = 0.625.
  - short_back: Example: If 5 relevant docs are retrieved out of 20 total relevant, what is recall? || 5/20 = 0.25.
  - short_back: Inverted index maps {{c1::term}} -> {{c2::postings list}}. || 

## Web Protocols 101
- Total cards: 117
- short_back: 26
- front_no_qmark: 1
- front_lowercase: 14
- samples:
  - short_back: HTTP is a {{c1::stateless}} request-response protocol. || 
  - short_back: HTTPS = HTTP over {{c1::TLS}}. || 
  - short_back: Common HTTP methods: {{c1::GET}}, {{c2::POST}}, {{c3::PUT}}, {{c4::PATCH}}, {{c5::DELETE}}. || 

## Web Scraping 101
- Total cards: 66
- short_back: 16
- front_lowercase: 13
- back_lowercase: 1
- samples:
  - short_back: What is a crawl frontier? || Queue of URLs to fetch.
  - short_back: {{c1::robots.txt}} lists crawl permissions. || 
  - short_back: {{c1::Crawl politeness}} means spacing requests per host. || 

