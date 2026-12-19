---
status: pending
tags: []
subject: Microbiology
topic: Parasitic
up: 285
---

# Cryptosporidium

### Classification and Etiology
Cryptosporidium is a diverse genus of intracellular, coccidian parasites belonging to the phylum Sporozoa (Apicomplexa). These parasites are important agents of waterborne diseases and [[AIDS#Opportunistic Infections|opportunistic infections]].

*   **Primary Human Pathogen:** Cryptosporidium parvum is the most common species infecting humans.
*   **Other Species:** Affect a wide range of hosts and can cause zoonotic infections:
    *   *Mammals:* Cryptosporidium felis, Cryptosporidium canis, Cryptosporidium muris
    *   *Birds:* Cryptosporidium meleagridis, Cryptosporidium baileyi
    *   *Fishes and Reptiles:* Cryptosporidium nasorum, Cryptosporidium crotali

### Morphology
The parasite exists in multiple morphological stages, but the most clinically relevant form is the oocyst.

*   **Oocyst:** It serves as both the **infective form** and the **diagnostic form**.
*   **Size:** Very small, measuring **4–6 µm** in diameter.
*   **Structure:** Round to oval, surrounded by a thick cyst wall.
*   **Internal contents:** A mature oocyst contains **four naked sporozoites**.

> [!warning] Diagram Alert
> Microscopic appearance of Cryptosporidium oocyst containing four internal sporozoites

### Transmission and Epidemiology
*   **Route:** Fecal-oral transmission.
*   **Sources of Infection:** 
    *   Ingestion of contaminated food or drinking water. 
    *   Farm run-off contaminating water supplies with feces from infected domestic animals (cattle).
*   **Resistance:** The oocyst is highly resistant to routine chlorination levels used in standard water treatment facilities.

### Pathogenesis
1.  Following ingestion, the oocyst reaches the small intestine.
2.  Excystation occurs, releasing the four sporozoites.
3.  The sporozoites attach to and invade the brush border epithelium (epithelial cells of the intestinal villi) of the lower small intestine.
4.  The parasite develops within the host cell but remains extracytoplasmic (intracellular but extracytoplasmic), leading to mucosal damage, inflammation, and diarrhea.

### Clinical Manifestations
The disease caused by this parasite is known as cryptosporidiosis. The severity of the clinical presentation depends heavily on the host's immune status.

| Immune Status | Clinical Features | Prognosis |
| :--- | :--- | :--- |
| **Immunocompetent hosts** | Asymptomatic carriage or mild to moderate watery diarrhea, abdominal cramps, and nausea. | Usually self-limiting; resolves without therapy within a few days to weeks. |
| **Immunocompromised hosts** (e.g., AIDS patients) | Severe, intractable, cholera-like watery diarrhea, significant weight loss, and malabsorption. | Can be life-threatening and prolonged; chronic infection occurs if the [[Antiretroviral Drugs\|CD4 count]] is critically low. |

### Laboratory Diagnosis
Due to its small size, specific diagnostic modalities are required to differentiate Cryptosporidium from other enteric pathogens. 

*   **Specimen:** Fresh stool sample or duodenal aspirates.
*   **Stool Concentration:** Used if the oocyst load is low (e.g., formalin-ether sedimentation technique or Sheather’s sugar flotation technique).

#### 1. Microscopy and Staining
*   **Modified acid-fast stain (Kinyoun's cold method / [[National Tuberculosis Elimination Program|Ziehl-Neelsen stain]]):** 
    *   The primary method for identifying Cryptosporidium.
    *   **Appearance:** Oocysts appear as bright red or pink, round structures (4–6 µm) against a blue background.
*   **Other Stains:** Rapid safranin methylene blue method, Carbol fuchsin negative staining.

#### 2. Immunodiagnostic Methods
*   **Direct fluorescent antibody staining:** 
    *   Considered the **gold standard test** for cryptosporidiosis.
    *   Uses fluorescent-labeled monoclonal antibodies directed against cyst wall antigens.
    *   **Appearance:** Oocysts exhibit brilliant green fluorescence. Highly sensitive and specific; also used for environmental water samples.
*   **[[Enzyme-linked immunosorbent assay]] (ELISA):** Detects *C. parvum*-specific coproantigen in the stool (sensitivity 66%–100%).
*   **Rapid immunochromatographic tests (ICT):** Triage parasite panels available for simultaneous detection of amoebiasis, giardiasis, and cryptosporidiosis.

#### 3. Molecular Diagnosis
*   **[[Molecular Diagnostics|Polymerase chain reaction]] ([[PCR]]):** Highly sensitive, capable of differentiating various species of *Cryptosporidium*.

### Treatment
Management strategies vary based on the patient's immune system capabilities.

*   **General Management:** Fluid and electrolyte replacement for dehydration.
*   **Immunocompetent Patients:** Often requires no pharmacological treatment as the infection is self-limiting.
*   **Immunocompromised Patients:**
    *   **[[Nitazoxanide]]:** Effective broad-spectrum antiparasitic agent used for acid-fast protozoal diarrhea.
    *   **[[Paromomycin]]:** An aminoglycoside that acts as a luminal agent by binding to 16S ribosomal RNA and inhibiting protein synthesis; provides some clinical improvement.
    *   **Antiretroviral therapy (Antiretroviral Drugs):** Crucial for HIV patients to reconstitute the immune system (elevate CD4+ T-cell count), which is essential for clearing the parasitic infection.

### High-Yield Mnemonic
**CRYPT** for **CRYPT**osporidium:
**C** - **C**olored red on **C**old Acid-Fast stain (Modified ZN)
**R** - **R**esistant to chlorination (Waterborne outbreaks)
**Y** - **Y**earns for **Y**oung/Immunocompromised (Severe in AIDS)
**P** - **P**aromomycin & **P**revent dehydration (Treatment)
**T** - **T**iny size (4–6 µm) with four sporozoites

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
