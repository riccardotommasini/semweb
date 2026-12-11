"""HTTP transport for the practice and homework. RDFLib parses SPARQL results."""
from io import BytesIO
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from rdflib.query import Result
from rdflib.plugins.sparql.parser import parseQuery


def endpoint_query(query, endpoint, timeout=45):
    """Send a SELECT/ASK query; reject explicitly incomplete endpoint responses."""
    parseQuery(query)
    request = Request(
        endpoint + '?' + urlencode({'query': query, 'format': 'json'}),
        headers={'Accept': 'application/sparql-results+json',
                 'User-Agent': 'SemanticWebTeachingNotebook/2.0 (educational SPARQL practice)'},
    )
    with urlopen(request, timeout=timeout) as response:
        state = response.headers.get('X-SQL-State', '')
        message = response.headers.get('X-SQL-Message', '')
        if (state and state != '00000') or 'incomplete' in message.lower() or response.headers.get('X-SPARQL-MaxRows'):
            raise RuntimeError('Incomplete endpoint result / Résultat incomplet. Retry later / Réessayez plus tard. ' + state + ' ' + message)
        return Result.parse(BytesIO(response.read()), format='json')
