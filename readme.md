*Created a while ago to combat the scalability and time limitations of the current backend systems used*:
- O(n) search times on average
- Ability to store one truth index allowing for stateless backend

# Inverted Corpus Indexing
Search engine tool specifically designed for corpus use that allows for hybrid search patterns like 'the OR an NOUN"

# Table of Contents
- [Motivation](#motivation)
- [Solution](#solution)
    - [Time Complexity](#time-complexity)
- [Query Formatting](#query-formatting)
- [API Usage](#api-usage)
- [Acknowledgement](#acknowledgement)

# Motivation
While working on some linguistic projects for my university, I noticed that existing tools (such as Elasticsearch) support positional searches like "the park"—useful for finding adjacent tokens—but they don’t handle mixed-type positional queries. For example, you can search for exact phrases or specific tokens, such as every occurrence of a noun, but not for hybrid patterns like "the NOUN". This project addresses that gap.

# Solution
This project uses positional sequence matching. Matches for each token are retrieved independently and then aligned by comparing position indices.

**For example,** if I have the following query:
>walk OR run to the NOUN

1. Candidates for 'walk', 'run', 'to', 'the, and 'NOUNS' are independently fetched in O(1) time efficiency.

2. In the case of 'walk OR run' the candidates are merged or the union of the two

3. Otherwise, progressively filter candidates with positional intersection.

## Time Complexity
The worst case is O(mn) assuming that:
- m is the number of tokens in the query
- n is the maximum number of candidate matchers per token

However, it is highly likely that for each pass, the candidate set will shrink AND in some cases it will be O(1) when the user only wants to search for a query with one token.

# Query formatting
Currently, the following tokens are supported:
- 'Actual' word
- 'Lemma' word
- Noun, Verb, Adjective, Adverb word classes
- Semantic categories

# API Usage
## POST /total/
**Request Body**
```JSON
{
  "query": [
    "string"
  ],
  "filters": [
    {
      "field": "string",
      "value": "string"
    }
  ]
}
```

**Request Response**
```JSON
{
  "absolute": "integer",
  "relative": "number"
}
```

# Acknowledgement
The on-disk corpus format used by this project (one token per line; pipe delimited) is inspired by a format used at Lancaster University. This project does not use Lancaster data or tagsets - only the storage format informed the implementation. All corpus data included in the repository is independent.
