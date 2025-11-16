I had Different approaches to consider before finalizing the current implementation

While building the QA system, I experimented with multiple solution paths before deciding on the current lightweight approach. Below are the main alternatives I considered

Naive Retrieval & Regex Parsing
This is what I have implemented finally, it fetch the dataset, detect intent using simple rules, then extract relevant values using regex and text matching.

Reason to use this:
Fast and less complcaited to use.
Easy to debug and explain
Good enough for structured queries like "what is the status of jet ski?"

Other Approach

1. Full Semantic Search with Embedding Matching(as I have used this in my work experience while working into RAG system)
   It Convert both question and all messages into embeddings and then using cosine similarity based on give question and embedding values stored, return top-K relevant messages. extract info only from those messages.

The reason I didn't pick it:
Complicated system for the give assessment
Extra infra and libraries for small dataset didn't make sense
Also, Embedding similarity may still return irrelevant messages if names overlap.
It will require better cleaning and chunking logic

2. Using spaCy & NLP Dependency Parsing
   I briefly tested spaCy to extract numeric dependency pairs: It helps in Removing fragile regex matching.
   Can handles synonyms automatically and Scales better when adding more intent rules and data.

The reason I didn't pick it:
Need extra installation and it will be complicated for the give sceanrio.

---

Data Insights:
I have analyze the dataset and identify anomalies /inconsistencies in the member data.

1. Some users ask for unrealistic quantities
   eg- Layla Kawaguchi mentioned needing 987 cufflinks.
   This is likely a hallucinated message or intentionally invalid business data. It forced me to introduce defensive logic so the system doesn’t treat every number as a real count

2. User Names Do NOT Always Match Query Intent
   Messages mention different people ordering things for other people
   eg- Sophia booked a car service for Layla
   If I natively extracted by string matching, I would tie the wrong quantity to the wrong person.

3. Semantically same, but different wording:
   People talk about:
   Going on holiday, Flying soon, Traveling this weekend, Trip to London, Booking a jet
   All expressing the same intent, but very different wording,required fuzzy matching.

4. Few Messages Contain Real Numeric Values
   Most messages are conversational ("Can you book a table?", "Secure a dinner reservation at Le Bernardin for my family of five")
   Less percentage of data actually contain quantities.

5. Missing category/metadata
   There is no "message type" or "domain classification" field, meaning ALL parsing logic must rely only on text.
   In a real production system, I'd request
   Event tagging (Booking / Purchase / Travel )
   Timestamp normalization
