from .Parse import parse_query

from app.models.Models import Query, SemanticGroup, POSTag, Filter

"""
This module is responsible for taking the search criteria and returning relevant matches.
"""

class Search:
    def __init__(self, indexing_service, metadata_service):
        self.indexing_service = indexing_service
        self.metadata_service = metadata_service
        print("[Search] Search service initialized")

    # Places elements from both lists into one (no requirement for matches to be in order)
    def _union_matches(self, matches1: list, matches2: list) -> list:
        if not matches1:
            return matches2
        if not matches2:
            return matches1
        
        seen = set()
        results = []

        for match_list in [matches1, matches2]:
            for match in match_list:
                if (match[0]) not in seen:
                    seen.add(match[0])
                    results.append(match)
        return results

    # Place elements into a list only if they are present in both (again no requirement for matches to be in order)
    def _intersect_matches(self, matches1: list, matches2: list) -> list:
        if not matches1:
            return []
        if not matches2:
            return []

        seen = {match[0] for match in matches1}
        results = []

        for match in matches2:
            # The word being compared is the one after the previous match
            # e.g. walk(1)|to(2) - checking if 1 
            if (match[0] - 1) in seen:
                results.append(match)

        return results

    def search(self, query: list[str], filters: list[Filter]) -> list[tuple[int, str]]:
        parsed_query:list[Query] = parse_query(query)

        # Check if there are any queries to match
        if parsed_query is False:
            print("[Search] No valid queries to match")
            print(query)
            return []
        
        current_matches = None # Allows for intersection/union with previous matches
        count = 0
        for query in parsed_query:
            matches = self.indexing_service.get(query.type, query.value)
            if current_matches is not None:
                # Indicates that this and the previous query are part of an OR clause
                # This means we want to create a union of the current and previous matches
                if query.or_clause:
                    current_matches = self._union_matches(current_matches, matches, count)
                # Indicates that a match must be both a part of the previous and current query
                # This means we want to create an intersection of the current and previous matches
                else:
                    current_matches = self._intersect_matches(current_matches, matches, count)
            else:
                current_matches = matches
            count += 1
        print(f"[Search] Produced {len(current_matches)} matches")
        return current_matches