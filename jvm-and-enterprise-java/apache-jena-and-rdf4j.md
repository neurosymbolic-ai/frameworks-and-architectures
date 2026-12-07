# Apache Jena & Eclipse RDF4J: Enterprise JVM `OWL`, `SPARQL` & Transactional `SHACL` Ontology Engines

[← `Frameworks & Architectures` Master List](../README.md) · [📊 26-Framework Matrix CSV](../data/frameworks-and-architectures-matrix.csv) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [🧭 `Ontologies`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

**[Apache Jena](https://github.com/apache/jena)** (`Apache-2.0`) and **[Eclipse RDF4J](https://github.com/eclipse-rdf4j/rdf4j)** (`EDL-1.0` / BSD-3-Clause-style) are foundational **pure symbolic** open-source **Java Semantic Web, `RDFS`/`OWL` subset reasoning, `JSON-LD`, `SPARQL 1.1`, and `W3C SHACL` validation frameworks**—they contain **no native neural component out of the box**. When paired externally in a Kautz Type 3 (`Neuro | Symbolic`) JVM pipeline with an LLM or neural extractor (such as [`ypipe/gliner-neuro-symbolic-extractor`](https://huggingface.co/ypipe/gliner-neuro-symbolic-extractor)), they provide **Open-World Assumption (`OWA`) entailment (`RDFS`/`OWL`)** and **closed-world `SHACL` constraint validation**.

---

## 1. Architectural Mechanics

1. **Apache Jena Hybrid Forward `RETE` + Backward Tabled `SLD` Reasoner:** Jena ships built-in `RDFS`, `OWL Micro/Mini` (covering `OWL 1` subsets under OWA; Jena `5.1+` adds `jena-ontapi` for `OWL 2` ontology modeling rather than a full `OWL 2 DL` tableaux reasoner), and custom `GenericRuleReasoner` engines combining forward-chaining `RETE` materialization (`is-a` transitive closure over [`SNOMED CT` / `FIBO` / `Schema.org`](https://github.com/neurosymbolic-ai/ontologies-and-schemas)) with on-demand tabled backward-chaining goal resolution.
2. **Eclipse RDF4J Transactional `ShaclSail` Airlock:** RDF4J's `ShaclSail` wraps a triple store in an **ACID closed-world validation gate**—when an AI agent attempts `connection.commit()` on a `SailRepositoryConnection`, `ShaclSail` validates the transaction delta against `W3C SHACL` shapes and throws a `RepositoryException` whose `getCause()` is a structured `ShaclSailValidationException` containing the exact `ValidationReport` tree if any cardinality, regex, datatype, or value-range constraint fails (the lower-level `SailConnection.commit()` throws `ShaclSailValidationException` directly).

---

## 2. Idiomatic Java 21 Blueprint (`Apache Jena` `JSON-LD` Ingestion + `SHACL` Gate)

```java
import org.apache.jena.graph.Graph;
import org.apache.jena.rdf.model.ModelFactory;
import org.apache.jena.riot.Lang;
import org.apache.jena.riot.RDFParser;
import org.apache.jena.shacl.ShaclValidator;
import org.apache.jena.shacl.Shapes;
import org.apache.jena.shacl.ValidationReport;

public class JsonLdShaclGate {
    public static ValidationReport verifySymbolizedJsonLd(String jsonLdPayload, Graph shaclShapesGraph) {
        var model = ModelFactory.createDefaultModel();
        RDFParser.fromString(jsonLdPayload, Lang.JSONLD11).parse(model);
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
| **Kautz Taxonomy Role** | **Pure Symbolic Engine $\rightarrow$ Type 3 (`Neuro \| Symbolic`) Verifier** when paired externally with a neural extractor or LLM (`OWA` `RDFS`/`OWL` entailment + closed-world `SHACL` validation) |
| **Key Strength** | Broad W3C standards support (`JSON-LD 1.1`, `SPARQL 1.1`, `OWL` subsets, `SHACL`, plus `RDF 1.2` working drafts/candidate specs), embedded storage (Apache Jena `TDB2`; Eclipse RDF4J `LMDBStore`), and transactional `ShaclSail` rollback |
| **Trade-Offs** | No native neural model; RDF4J has no native `OWL 2 DL` reasoner (focusing on `RDFS` and `SHACL` while delegating `OWL 2` to external tools like OWL API/HermiT/GraphDB), and Jena's built-in rule reasoners cover `OWL 1` subsets rather than full `OWL 2 DL` tableaux over `300k+`-concept ontologies (`SNOMED CT`) where specialized `OWL 2 EL` reasoners (`ELK`) excel |
| **Repositories & Licenses** | [`apache/jena`](https://github.com/apache/jena) (`Apache-2.0`) · [`eclipse-rdf4j/rdf4j`](https://github.com/eclipse-rdf4j/rdf4j) (`EDL-1.0` BSD-3-Clause-style) |
