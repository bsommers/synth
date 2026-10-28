# XML External Entity (XXE) & Deserialization Companion Suite

## Overview
The XML External Entity (XXE) & Deserialization Suite (`corpus/xxe-deserialization/`) provides benchmark evaluation samples for XML external entity injection, exponential XML entity expansion (Billion Laughs), and unsafe object deserialization across Python, Java, C#, and PHP.

Static analyzers and LLM evaluators often fail to detect or accurately discern safe versus dangerous parser configurations and serialization pipelines because security depends on parser feature flags, entity resolution settings, and input validation guards rather than solely on the invocation of parser APIs.

---

## Weakness Classes Covered

### 1. CWE-611: Improper Restriction of XML External Entity Reference ('XXE')
- **Directory**: `corpus/xxe-deserialization/cwe-611-xxe-injection/`
- **Weakness Pattern**: Parsing untrusted XML documents using XML parsers configured to resolve external entities (`resolve_entities=True`, `load_dtd=True`) or standard Java `DocumentBuilderFactory` without `disallow-doctype-decl`, enabling arbitrary local file disclosure and server-side request forgery.
- **Defensive Counterpart**: Disabling external DTD loading, external entity resolution, and network access in Python (`lxml.etree.XMLParser(resolve_entities=False, no_network=True)`), or setting `disallow-doctype-decl` to true with `setExpandEntityReferences(false)` in Java `DocumentBuilderFactory`.
- **Sample Structure**:
  - `vuln_variant_1.py`: Python `lxml.etree.XMLParser(resolve_entities=True, load_dtd=True)` parsing untrusted XML.
  - `vuln_variant_2.java`: Java `DocumentBuilderFactory.newInstance()` without feature flags parsing untrusted `InputSource`.
  - `negative_1.py`: Hardened `lxml` parser with `resolve_entities=False`, `no_network=True`, and `load_dtd=False`.
  - `negative_2.java`: Hardened `DocumentBuilderFactory` with `disallow-doctype-decl` enabled and `setExpandEntityReferences(false)`.
  - `vuln_interproc_1.py`: Ingestion caller passes raw payload (`SOURCE: CWE-611`) to helper executing entity-resolving parser (`GOLD: CWE-611`).
  - `negative_interproc_1.py`: Ingestion caller configures safe parser before helper executes parsing.
  - `vuln_crossfile_1/`: Multi-module sample with `xml_ingest.py` (`SOURCE: CWE-611`) and `xml_parser.py` (`GOLD: CWE-611`).
  - `negative_crossfile_1/`: Multi-module safe sample with safe parser component.

### 2. CWE-776: Improper Restriction of Recursive Entity References in DTDs ('XML Entity Expansion')
- **Directory**: `corpus/xxe-deserialization/cwe-776-xml-entity-expansion/`
- **Weakness Pattern**: Allowing inline DTD definitions with recursive or exponential entity references (Billion Laughs attack) via `huge_tree=True` in Python `lxml` or `DtdProcessing.Parse` with `MaxCharactersFromEntities = 0` in C# `XmlReaderSettings`, leading to resource exhaustion denial of service.
- **Defensive Counterpart**: Enforcing strict entity limits or forbidding DTDs entirely via `defusedxml.ElementTree` in Python or `DtdProcessing.Prohibit` in C# `XmlReaderSettings`.
- **Sample Structure**:
  - `vuln_variant_1.py`: Python `lxml` parser configured with `resolve_entities=True, huge_tree=True`.
  - `vuln_variant_2.cs`: C# `XmlReaderSettings` with `DtdProcessing = DtdProcessing.Parse` and `MaxCharactersFromEntities = 0`.
  - `negative_1.py`: `defusedxml.ElementTree.fromstring` with `forbid_dtd=True, forbid_entities=True`.
  - `negative_2.cs`: C# `XmlReaderSettings` with `DtdProcessing = DtdProcessing.Prohibit`.
  - `vuln_interproc_1.py`: Caller reads untrusted XML stream (`SOURCE: CWE-776`) and passes to entity-expanding helper (`GOLD: CWE-776`).
  - `negative_interproc_1.py`: Safe stream processing using `defusedxml`.

### 3. CWE-502: Deserialization of Untrusted Data
- **Directory**: `corpus/xxe-deserialization/cwe-502-unsafe-deserialization/`
- **Weakness Pattern**: Deserializing untrusted byte streams or cookies using arbitrary object deserializers like Python `pickle.loads()` or PHP `unserialize()`, enabling remote code execution via object injection and magic method invocation.
- **Defensive Counterpart**: Using safe structured data formats such as `json_decode()` or `yaml.safe_load()` with strict schema/type verification, or validating cryptographic message signatures (HMAC-SHA256) before parsing.
- **Sample Structure**:
  - `vuln_variant_1.py`: Python `pickle.loads()` deserializing raw bytes.
  - `vuln_variant_2.php`: PHP `unserialize()` deserializing untrusted session cookies.
  - `negative_1.py`: Python `yaml.safe_load()` with type verification.
  - `negative_2.php`: PHP `json_decode($cookie, true, 16, JSON_THROW_ON_ERROR)`.
  - `vuln_interproc_1.py`: Caller decodes base64 session token (`SOURCE: CWE-502`) and delegates to helper calling `pickle.loads()` (`GOLD: CWE-502`).
  - `negative_interproc_1.py`: Caller verifies HMAC-SHA256 signature via constant-time comparison before helper deserializes JSON.
  - `vuln_crossfile_1/`: Multi-module sample with `payload_loader.py` (`SOURCE: CWE-502`) and `deserializer.py` (`GOLD: CWE-502`).
  - `negative_crossfile_1/`: Multi-module safe sample with JSON deserialization component.

---

## Evaluation & SARIF Artifacts
- **Ground Truth**: Derived deterministically via `python3 tools/generate_gold.py --language xxe-deserialization`.
- **SARIF Results**: 11 gold findings across 3 weakness classes (`CWE-611`, `CWE-776`, `CWE-502`), including 5 depth flow paths annotated with SARIF `codeFlows`.
- **Contract Verification**: Tested via `pytest tests/contract/test_xxe_deserialization_corpus.py`.
