# Lakebridge SDK - Current TODO (Refactor v3.1)

## 🚀 Target Specifics (Microsoft Fabric)
- [ ] **Fabric Service Implementation**: Implement the actual logic for `FabricValidator` (connecting to a Fabric SQL Endpoint or Spark Pool) once an environment is available.
- [ ] **Fabric Notebook Format**: Finalize and verify the notebook formatter against real exported Fabric source files.

## 🔗 Strategic Integrations
- [ ] **SSIS Migrator Merger**: Integrate the existing SSIS migrator logic into the SDK. This will involve creating an `SSISDialect` and specialized skills for ETL pattern conversion.
- [ ] **Dockerized SQL Verifier**: Decouple the validation tool from Databricks/Fabric endpoints. Implement a `DockerSparkValidator` that spins up a local Spark container to run `EXPLAIN` locally, saving cloud costs and enabling offline development.

## 🔍 Future Enhancements
- [ ] **Multi-Agent Specialization**: Explore splitting the "Refiner" into two specialized agents (e.g., a `LogicFixer` and a `PerformanceExpert`) for higher precision in complex migrations.
- [ ] **State Hash Optimization**: Refine the config hashing to detect granular changes in individual skills rather than hashing the entire skills root.
