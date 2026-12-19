---
status: pending
tags: []
subject: Microbiology
topic: Miscellaneous
up: 629
---

# Congenital Trypanosomiasis

### Congenital Trypanosomiasis ([[Chagas Disease]])

**Etiology and Epidemiology**
*   **Causative Agent:** [[Trypanosoma cruzi]], a hemoflagellate protozoan. 
*   **Disease:** It causes American trypanosomiasis, commonly known as Chagas disease.
*   **Transmission:** While typically transmitted via the feces of the reduviid bug (triatomine bug) contaminating a skin break or the conjunctiva, it can also be transmitted vertically from an infected mother to her fetus, resulting in congenital infection. 

**Pathogenesis and Clinical Features**
*   **Cellular Invasion:** The parasite enters the host and transforms into the intracellular amastigote form, which multiplies within various tissues including the reticuloendothelial system and striated muscles.
*   **Acute Manifestations:** Acute infection is common in children. Congenital cases can present with [[fever]] and [[Chronic Liver Disease|hepatosplenomegaly]].
*   **Chronic Complications:** If untreated, survivors may later develop severe chronic complications such as cardiomyopathy and megacolon.

**Laboratory Diagnosis**
Diagnosis of congenital trypanosomiasis relies heavily on detecting the parasite or its genetic material, as maternal antibodies can cross the placenta and render standard neonatal serology unreliable in early life.

| Diagnostic Modality | Details | Clinical Utility |
| :--- | :--- | :--- |
| **[[Newer Diagnostic Methods of Parasites#Molecular Methods\|Molecular Methods]]** | [[Molecular Diagnostics\|Polymerase chain reaction]] ([[PCR]]) detecting *T. cruzi* specific kinetoplast DNA or nuclear DNA. | **Gold Standard for Congenital Infection.** Highly sensitive (can detect 1 trypomastigote per 20 mL of blood) and excellent for monitoring treatment response. |
| **[[Carcinoma of Oral Cavity and Tongue#Microscopy\|Microscopy]]** | Peripheral blood microscopy using wet mounts or thick/thin smears stained with Giemsa stain. | Detects highly motile, typically 'C' shaped trypomastigotes. |
| **Serology** | Detection of antibodies using [[Enzyme-Linked Immunosorbent Assay\|ELISA]], Indirect fluorescent antibody (IFA), or Complement fixation test (CFT). | Useful for confirming maternal infection or chronic disease, but less definitive in neonates due to passively transferred maternal IgG. |
| **Culture Methods** | Cultivation on NNN medium or Yaeger's LIT medium. | Used for isolation but rarely utilized for rapid clinical decision-making. |

> [!warning] Diagram Alert
> Schematic flowchart detailing the diagnostic algorithm for congenital Trypanosoma cruzi infection in neonates, comparing PCR timelines with microscopic blood examination

**Treatment**
Treatment is most effective during the acute or congenital phase of the disease.
*   **Benznidazole:** Used as a primary antiparasitic agent.
*   **Nifurtimox:** Administered as an alternative. The pediatric dosage is 15–20 mg/kg given in four divided doses for a prolonged duration of 90–120 days.

**Mnemonic**
To remember the key features of congenital and acute *T. cruzi* infection, use **CHAGAS**:
*   **C** - Congenital infection / Cardiomyopathy (chronic)
*   **H** - Hepatosplenomegaly
*   **A** - Amastigote (multiplying intracellular form)
*   **G** - Giemsa stain shows C-shaped trypomastigotes
*   **A** - American trypanosomiasis
*   **S** - Specific PCR is the best diagnostic tool for neonates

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
