"""Legacy RDF/JSON file conversion, including blank-node identity within a file."""
import json
from rdflib import Graph,URIRef,BNode,Literal


def write_rdf_json(graph,path):
    def key(term):
        return '_:' + str(term) if isinstance(term,BNode) else str(term)
    data={}
    for s,p,o in graph:
        if isinstance(o,URIRef):value={'type':'uri','value':str(o)}
        elif isinstance(o,BNode):value={'type':'bnode','value':key(o)}
        else:
            value={'type':'literal','value':str(o)}
            if o.language:value['lang']=o.language
            elif o.datatype:value['datatype']=str(o.datatype)
        data.setdefault(key(s),{}).setdefault(str(p),[]).append(value)
    path.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')


def read_rdf_json(path):
    nodes={}
    def resource(value):
        if value.startswith('_:'):
            return nodes.setdefault(value,BNode())
        return URIRef(value)
    graph=Graph()
    for subject,predicates in json.loads(path.read_text(encoding='utf-8')).items():
        for predicate,objects in predicates.items():
            for obj in objects:
                value=resource(obj['value']) if obj['type'] in ('uri','bnode') else Literal(obj['value'],lang=obj.get('lang'),datatype=obj.get('datatype'))
                graph.add((resource(subject),URIRef(predicate),value))
    return graph
