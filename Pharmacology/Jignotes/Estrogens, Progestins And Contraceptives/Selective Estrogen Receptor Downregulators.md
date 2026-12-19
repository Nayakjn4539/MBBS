---
status: pending
tags: []
subject: Pharmacology
topic: Estrogens, Progestins And Contraceptives
up: 302
---

# Selective Estrogen Receptor Downregulators

### Selective Estrogen Receptor Downregulators (SERDs)

**Overview**
Selective Estrogen Receptor Downregulators (SERDs) represent a distinct class of antiestrogens designed to completely antagonize estrogen signaling within target tissues. The prototype and most clinically relevant drug in this class is Fulvestrant.

**Mechanism of Action**
*   **Receptor Binding:** Fulvestrant competitively binds to the estrogen receptor (ER). It possesses a significantly higher affinity for the ER compared to older agents like tamoxifen.
*   **Receptor Degradation:** Upon binding, the drug destabilizes the estrogen receptor and promotes its rapid degradation (down-regulation). 
*   **Pure Antagonism:** Unlike [[Selective Estrogen Receptor Modulators]] (SERMs), which have mixed agonistic and antagonistic properties depending on the target tissue, SERDs exhibit *pure antiestrogenic activity* and have zero estrogenic agonism.
*   **Transcriptional Inhibition:** The destruction of the ER leads to a complete suppression of ER-responsive gene function and an interruption of estrogen signaling.

> [!warning] Diagram Alert
> flowchart showing the binding of fulvestrant to the estrogen receptor leading to receptor destabilization and degradation

**Pharmacokinetics of Fulvestrant**
*   **Route of Administration:** Administered via monthly intramuscular injections deep into the buttock.
*   **Dosage:** Usually given in doses of 250 to 500 mg per vial.
*   **Absorption and Elimination:** The drug is slowly absorbed from the injection site into the systemic circulation, resulting in a highly prolonged elimination half-life of more than one month.

**Therapeutic Indications**
*   **Metastatic Disease:** Fulvestrant is indicated primarily as a monotherapy for the treatment of hormone receptor positive metastatic breast cancer.
*   **Refractory Cases:** Because of its higher affinity for the estrogen receptor and its pure antagonistic effect (destabilization and degradation of the receptor), it is highly efficacious in managing tamoxifen resistant breast cancer cases.

**Comparative Features: SERMs vs. SERDs**

| Pharmacological Feature | Selective Estrogen Receptor Modulators (e.g., Tamoxifen) | Selective Estrogen Receptor Downregulators (e.g., Fulvestrant) |
| :--- | :--- | :--- |
| **Mechanism at Receptor** | Modulates receptor conformation | Destabilizes and degrades the receptor |
| **Intrinsic Activity** | Partial agonist in specific tissues (e.g., [[uterus]], bone) | Pure antagonist (no estrogenic activity) |
| **Route of Administration** | Oral administration | Deep intramuscular injections |
| **Clinical Utility Profile** | First-line therapy, but target tissues can develop resistance | Highly effective in tamoxifen resistant breast cancer |

**Mnemonic to remember Fulvestrant**
To quickly recall the unique profile of Fulvestrant, remember **FUL**:
*   **F**ull antagonist (pure antiestrogen; no partial agonist activity).
*   **U**sed in tamoxifen resistance.
*   **L**ong half-life (requires only monthly intramuscular injections).

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
