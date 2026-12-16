# Documentation portal

[Español](#español)

The F.I.E.L.D. portal is a self-contained bilingual HTML application generated into [docs/index.html](../index.html). It provides a stage map, artifact pages, handoffs, decision gates, full Markdown documentation, templates and search. Download the HTML and open it locally, or serve it with GitHub Pages. GitHub's file viewer displays HTML source.

## Build and verify

From the repository root, using Python 3.10 or newer

~~~sh
python -m pip install -r docs/site/requirements.txt
python scripts/build-docs.py
python scripts/build-docs.py --check
python scripts/check-docs.py
~~~

Commit the generated docs/index.html alongside changes to source documents. The portal has no runtime network dependencies. Markdown is required only to build it.

## Sources and maintenance

- contracts/stages.json and contracts/artifacts.json define stage and artifact IDs.
- templates/en/ and templates/es/ supply the working templates, split into individual artifact pages.
- docs/en/ and docs/es/ supply the guides and reference pages.
- docs/site/workflow-guidance.json and the input map in scripts/build-docs.py summarize the proposed handoffs and input guidance from the artifact-flow guide.
- docs/site/ contains the portal's source HTML, CSS and JavaScript.

Update both languages and the guidance when contracts or the playbook change. Run the build and checks before committing. The portal does not record engagement approvals.

## GitHub Pages

Set Settings → Pages → Build and deployment → Source to GitHub Actions. Run the **Publish documentation** workflow from the Actions tab on the desired branch. It builds and verifies the portal before deployment. Publishing requires the repository's Pages permissions and may require environment approval. No deployment runs automatically.

## Español

El portal reúne las etapas, los artefactos, los handoffs, las decisiones y la documentación Markdown en una aplicación HTML bilingüe. Descargá [docs/index.html](../index.html) y abrilo localmente, o publicalo con GitHub Pages. GitHub muestra el código del archivo HTML en su visor.

Usá los comandos anteriores para regenerar y verificar el portal. Conservá los cambios de docs/index.html en el mismo commit que las fuentes. Los contratos definen los IDs. Las plantillas aportan el contenido de trabajo. La guía de flujo y workflow-guidance.json describen las entradas y los handoffs propuestos. Actualizá ambos idiomas cuando cambie el método.

Para publicarlo, elegí GitHub Actions como origen en Settings → Pages y ejecutá **Publish documentation** desde Actions. La publicación requiere los permisos de Pages y puede requerir aprobación del entorno. El workflow es manual.
