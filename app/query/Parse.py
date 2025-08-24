from app.models.Models import Query, SemanticGroup, POSTag

"""
Responsible for taking the given query and parsing it into a structured format.
"""

def parse_query(query: list[str]) -> list[Query] | bool:
    queries = list[Query]()

    for q in query:
        # Split the query into components
        components = q.split(' ')

        # If the query contains an OR at the start, set is_or_clause and remove from components
        is_or_clause = False
        if components[0].upper() == "OR":
            is_or_clause = True
            components = components[1:]

        # If the query has a single component, it can either be a normal word OR general semantic group/part of speech
        if len(components) == 1:
            if components[0].isupper():
                if components[0] in SemanticGroup.__members__:
                    queries.append(Query(type=SemanticGroup(components[0].lower()), value=None, or_clause=is_or_clause))
                elif components[0] in POSTag.__members__:
                    queries.append(Query(type=POSTag(components[0].lower()), value=None, or_clause=is_or_clause))
                else:
                    return False
            else:
                queries.append(Query(type='actual', value=components[0].lower(), or_clause=is_or_clause))

        # If the query has two components, it can either be a headword query or a clarified part of speech query
        elif len(components) == 2:
            # Check if headword query
            if components[1] == "HEADWORD":
                queries.append(Query(type='lemma', value=components[0].lower(), or_clause=is_or_clause))
            elif components[0].islower() and components[1].upper() in POSTag.__members__:
                queries.append(Query(type=POSTag(components[1].lower()), value=components[0].lower(), or_clause=is_or_clause))
            else:
                return False
    return queries

# Test query parsing if ran standalone
if __name__ == "__main__":
    test_query = ["NOUN", "OR ADVERB"]
    queries: list[Query] = parse_query(test_query)
    print(queries)