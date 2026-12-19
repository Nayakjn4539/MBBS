---
status: pending
tags: []
subject: Microbiology
topic: Miscellaneous
up: 615
---

# Ocular Toxoplasmosis

**Etiology and Parasite Biology**
Ocular toxoplasmosis is an infection of the eye caused by [[Toxoplasma gondii]], an obligate intracellular `coccidian parasite (a type of `sporozoan).

- **Definitive Host:** Cats and other felines (where sexual reproduction occurs, producing the `oocyst).
- **Intermediate Hosts:** `Humans, `rodents, sheep, `cattle, and `pigs.

| Parasite Stage  | Key Characteristics                                                | Relevance to Transmission & Disease                                                                                                                                                             |
| :-------------- | :----------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Tachyzoites** | Rapidly growing, comma-shaped/crescent-shaped intracellular forms. | Found in early, acute infections. Directly destroy cells. Transmitted via [[Cross Matching and Principles of Blood Transfusion\|blood transfusion]] or `placenta (transplacental transmission). |
| **Bradyzoites** | Slowly growing forms contained within `tissue cysts.               | Found in chronic/latent infections in `muscle tissue, `brain tissue, and the `eye. Transmitted by ingesting undercooked `meat.                                                                  |
| **Oocysts**     | Excreted exclusively in cat feces.                                 | Humans ingest sporulated `oocysts` through contaminated food or water.                                                                                                                          |

> [!warning] Diagram Alert
> flowchart illustrating the life cycle of toxoplasma gondii showing transmission from felines to intermediate hosts and humans via oocysts and tissue cysts

**Pathogenesis of Ocular Disease**
When `sporozoites or `bradyzoites`are ingested, they invade the`intestinal epithelium and transform into `tachyzoites`.

1. **Dissemination:** `Tachyzoites` multiply actively and disseminate via the bloodstream and `lymphatic system to distant organs, notably the [[central nervous system]] and the [[retina]].
2. **Cellular Destruction:** The rapidly multiplying `tachyzoites` directly destroy parenchymal cells and `retinal cells.
3. **Cyst Formation and Reactivation:** Eventually, the parasite transforms into `bradyzoites`, forming dormant `tissue cysts` in the `eye`. Rupture of these cysts later in life causes severe localized [[inflammation]], blockage of blood vessels, and [[Tissue Necrosis|necrosis]].

**Clinical Manifestations**
While infections in normal, immunocompetent human hosts are usually asymptomatic (or present with mild `lymphadenopathy), ocular toxoplasmosis specifically presents as **retinochoroiditis** (or `chorioretinitis).

- **Symptoms:** Patients typically experience `blurred vision and visual field loss.
- **Congenital Toxoplasmosis:** `Toxoplasma gondii` is a major cause of [[blindness]] in newborns. `Transplacental transmission can lead to devastating consequences if the mother acquires a primary infection during pregnancy.
- **Immunocompromised Patients (e.g., [[AIDS]]):** In patients with [[human immunodeficiency virus]], `ocular toxoplasmosis frequently occurs due to the reactivation of a latent infection when the `CD4+ T cell count severely declines.

> **Mnemonic for Congenital Toxoplasmosis Classic Triad:**
> **C-H-I-C**
> **C**horioretinitis (Ocular Toxoplasmosis)
> **H**ydrocephalus
> **I**ntracranial **C**alcifications

> [!warning] Diagram Alert
> fundoscopic view of the retina showing severe active retinochoroiditis characterized by fluffy yellow-white retinal lesions and associated inflammation

**Laboratory Diagnosis**
Diagnosis relies on a combination of clinical presentation, serology, and molecular methods.

- **Serology (Antibody Detection):**
  - **Sabin-Feldman dye test:** The gold standard for detecting specific [[antibodies]].
  - **[[Enzyme-linked immunosorbent assay]] (ELISA):** Detects specific IgM and IgG `antibodies`.
  - **Indirect fluorescent antibody test (IFA)** and **Indirect hemagglutination test (IHA)** are also utilized.
- **Microscopy:** `Giemsa stain or `Periodic acid-Schiff stain (PAS) of biopsy materials or bodily fluids can visualize comma-shaped `tachyzoites` or `tissue cysts`.
- **Molecular Methods:** [[Molecular Diagnostics|Polymerase chain reaction]] (PCR) is highly sensitive and specific for detecting `Toxoplasma DNA in [[cerebrospinal fluid]], [[amniotic fluid]], or ocular fluids.
- **Animal Inoculation:** `Intraperitoneal inoculation of clinical samples into healthy mice can isolate the parasite, though it is time-consuming.

**Treatment**
Treatment aims to halt parasite multiplication, particularly during active `retinitis.

- **Standard Therapy:** The drugs of choice are **[[Pyrimethamine]]** combined with **[[Sulfadiazine]]**.
- **Pregnancy:** **[[Spiramycin]]** is the drug of choice for pregnant women to prevent `fetal transmission.
- **AIDS Patients:** Require aggressive treatment and often lifelong suppressive maintenance therapy to prevent relapse of [[Toxoplasma encephalitis]] and `chorioretinitis`.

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
