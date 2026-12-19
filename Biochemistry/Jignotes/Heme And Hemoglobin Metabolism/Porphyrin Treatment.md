---
status: pending
tags: []
subject: Biochemistry
topic: Heme And Hemoglobin Metabolism
up: 585
---

# Porphyrin Treatment

### General Management of Acute Porphyria Attacks
The management of acute hepatic porphyrias (e.g., [[Acute Intermittent Porphyria]], Variegate Porphyria) is primarily symptomatic and focuses on arresting the overproduction of toxic heme precursors (like delta-aminolevulinic acid and [[porphobilinogen]]) by downregulating the enzyme [[ALA synthase]] (ALAS1).

*   **Avoidance of Precipitating Factors:** Patients must strictly avoid drugs that induce the [[cytochrome P450]] microsomal drug-oxidation system (e.g., [[barbiturates]], griseofulvin, [[Alcohol - Acute and Chronic|ethanol]]). The induction of cytochrome P450 consumes [[heme]], triggering a compensatory derepression of ALA synthase and exacerbating the attack. 
*   **Medical Support:** Active management of pain, nausea, and vomiting is essential during an acute crisis.
*   **Carbohydrate Loading (Intravenous Glucose):** Administration of large amounts of [[carbohydrates]] (via IV [[glucose]]) is a front-line therapy. A high cellular concentration of glucose prevents the induction of ALA synthase, mitigating the accumulation of toxic intermediates.
*   **Hematin / Hemin Administration:** Intravenous injection of hemin or hematin provides exogenous heme, which acts as a negative regulator. It causes feedback repression of ALA synthase synthesis, effectively diminishing the production of harmful heme precursors.
*   **Emerging Molecular Therapies:**
    *   **Gene Therapy:** Liver-directed [[Recombinant DNA technology#Gene Therapy|gene therapy]] utilizing an Adeno Associated Viral vector (AAV-HMBS) has been developed to prevent drug-induced attacks in Acute Intermittent Porphyria.
    *   **RNA Interference (RNAi):** Hepatic-targeted RNA interference therapy designed to inhibit elevated ALAS-1 mRNA has shown efficacy in reducing ongoing acute attacks.

> **Mnemonic for Acute Porphyria Treatment:** 
> **HAG** 
> **H**emin / **H**ematin (IV)
> **A**void cytochrome P450 inducers (barbiturates, alcohol)
> **G**lucose (Carbohydrate loading)

> [!warning] Diagram Alert
> flowchart showing mechanism of hemin and glucose causing feedback inhibition of ala synthase to arrest porphyria attacks

### Management of Cutaneous Photosensitivity Porphyrias
Patients with porphyrias presenting with cutaneous photosensitivity (e.g., [[Porphyria Cutanea Tarda]], [[Congenital Erythropoietic Porphyria]], Erythropoietic Protoporphyria) accumulate uncolored porphyrinogens that are oxidized by light into colored, photoactive [[porphyrins]]. Excitation of these porphyrins by light generates oxygen radicals that damage [[lysosomes]] and cellular membranes.

*   **General Photoprotection:** Strict avoidance of sunlight and regular use of sunscreens.
*   **Free Radical Scavengers:** Administration of oral beta-carotene (provitamin A) lessens photosensitivity by scavenging free radicals and minimizing oxidative tissue damage.

#### Specific Therapies for Cutaneous Porphyrias

| Porphyria Type | Targeted Therapeutic Interventions |
| :--- | :--- |
| **Porphyria Cutanea Tarda (PCT)** | 1. **Phlebotomy**: Repeated blood removal to reduce hepatic iron overload.<br>2. **Antimalarials**: Low-dose regimens of [[chloroquine]] or hydroxychloroquine.<br>3. **[[Erythropoietin]]**: For patients with concurrent [[Chronic renal failure\|end-stage renal disease]]. |
| **Erythropoietic Protoporphyria (EPP)** | 1. **Beta-carotene**: Improves sunlight tolerance.<br>2. **Afamelanotide**: An alpha Melanocyte-stimulating hormone analog utilized to increase skin pigmentation and light tolerance. |
| **Congenital Erythropoietic Porphyria (CEP)** | 1. **Beta-carotene**: To protect from sunlight.<br>2. **Gene therapy**: Using human cDNA UROS retroviral vectors. |

### Therapeutic Application: Porphyrins in Cancer Phototherapy
The unique photodynamic properties of porphyrins are harnessed therapeutically in the treatment of certain malignancies, a procedure known as cancer phototherapy.

*   **Mechanism of Action:** Tumors selectively take up and concentrate more porphyrins than normal, healthy tissues. 
*   **Clinical Application:** Hematoporphyrin or related compounds are administered to the patient. The tumor site is then intentionally exposed to an argon laser.
*   **Cytotoxic Effect:** The laser light excites the concentrated porphyrins, producing highly reactive oxygen radicals that exert targeted, cytotoxic effects on the tumor cells while relatively sparing surrounding healthy tissue.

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
