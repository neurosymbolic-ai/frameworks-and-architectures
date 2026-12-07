# Apache Jena & Eclipse RDF4J: Enterprise JVM `OWL`, `SPARQL` & Transactional `SHACL` Ontology Engines

[← `Frameworks & Architectures` Master List](../README.md) · [📊 26-Framework Matrix CSV](../data/frameworks-and-architectures-matrix.csv) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [🧭 `Ontologies`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

**[Apache Jena](https://github.com/apache/jena)** (`Apache-2.0`) and **[Eclipse RDF4J](https://github.com/eclipse-rdf4j/rdf4j)** (`EDL-1.0` / BSD-style) are the foundational open-source **Java Semantic Web, `OWL`/`RDFS` reasoning, `JSON-LD`, `SPARQL 1.1`, and `W3C SHACL` validation frameworks**. In JVM neuro-symbolic pipelines, they bridge **Stage 1 Symbolizers** (such as [`ypipe/gliner-neuro-symbolic-extractor`](https://huggingface.co/ypipe/gliner-neuro-symbolic-extractor) and [`iunera/json-ld-markdown`](https://github.com/iunera/json-ld-markdown)) directly into **closed-world ontology verification**.

---

## 1. Architectural Mechanics

1. **Apache Jena Hybrid Forward `RETE` + Backward Tabled `SLD` Reasoner:** Jena ships built-in `RDFS`, `OWL Micro/Mini`, and custom `GenericRuleReasoner` engines combining forward-chaining `RETE` materialization (`is-a` transitive closure over [`SNOMED CT` / `FIBO` / `Schema.org`](https://github.com/neurosymbolic-ai/ontologies-and-schemas)) with on-demand tabled backward-chaining goal resolution.
2. **Eclipse RDF4J Transactional `ShaclSail` Airlock:** RDF4J's `ShaclSail` wraps any triple store in an **ACID transaction gate**—when an AI agent attempts `connection.commit()`, `ShaclSail` validates the delta against `W3C SHACL` shapes and throws a structured `ShaclSailValidationException` containing the exact `ValidationReport` tree if any cardinality, regex, datatype, or value-range constraint fails!

---

## 2. Idiomatic Java 21 Blueprint (`Apache Jena` `JSON-LD` Ingestion + `SHACL` Gate)

```java
import org.apache.jena.graph.Graph;
import org.apache.jena.riot.Lang;
import org.apache.jena.riot.RDFDataMgr;
import org.apache.jena.shacl.ShaclValidator;
import org.apache.jena.shacl.Shapes;
import org.apache.jena.shacl.ValidationReport;
import java.io.StringReader;

public class JsonLdShaclGate {
    public static ValidationReport verifySymbolizedJsonLd(String jsonLdPayload, Graph shaclShapesGraph) {
        var model = org.apache.jena.rdf.model.ModelFactory.createDefaultModel();
        RDFDataMgr.read(model, new StringReader(jsonLdPayload), null, Lang.JSONLD11);
        Shapes shapes = Shapes.parse(shaclShapesGraph);
        ValidationReport report = ShaclValidator.get().validate(shapes, model.getGraph());
        if (!report.conforms()) {
            throw new IllegalStateException("SHACL_AIRLOCK_REJECTED: " + report.getEntries());
        }
        return report;
    }
}
```

---

## 3. Architecture Profile & Production Trade-Offs

| Dimension | Specification & Engineering Trade-Off |
| :--- | :--- |
| **Kautz Taxonomy Role** | **Type 3 (`Neuro \\| Symbolic`) Ontology & Closed-World Graph Verifier** |
| **Key Strength** | 100% W3C standards compliance (`JSON-LD 1.1`, `RDF 1.2`, `SPARQL 1.1`, `OWL`, `SHACL`), embedded `TDB2`/`LMDB` storage, and transactional `ShaclSail` rollback |
| **Trade-Offs** | Full `OWL 2 DL` reasoning over `300k+`-concept ontologies (`SNOMED CT`) is faster in specialized `OWL 2 EL` reasoners (`ELK`) than generic `OWL DL` tableaux |
| **Repositories & Licenses** | [`apache/jena`](https://github.com/apache/jena) (`Apache-2.0`) · [`eclipse-rdf4j/rdf4j`](https://github.com/eclipse-rdf4j/rdf4j) (`EDL-1.0` BSD) |
