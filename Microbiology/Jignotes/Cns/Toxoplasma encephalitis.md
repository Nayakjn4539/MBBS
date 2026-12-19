---
status: pending
tags: []
subject: Microbiology
topic: Cns
up: 478
---

# Toxoplasma encephalitis

### Etiology and Epidemiology
*   **Causative Agent:** [[Toxoplasma gondii]], an obligate intracellular sporozoan parasite.
*   **Target Population:** It is one of the most common opportunistic parasitic infections in patients with acquired immune deficiency syndrome (AIDS). 
*   **Onset:** Toxoplasma encephalitis (TE) typically develops when the CD4+ T cell count falls below 100/µL.
*   **Source of Infection:** In immunocompromised individuals, the disease usually occurs due to the reactivation of a latent infection (reemergence of encysted organisms in the brain) rather than a newly acquired exogenous infection.

### Pathogenesis
The parasite exists in two forms during human infection, both of which contribute to the pathology:
1.  **Tachyzoites:** The rapidly multiplying forms that directly invade and destroy host parenchymal and reticuloendothelial cells, leading to necrotizing encephalitis and acute inflammatory responses.
2.  **Bradyzoites:** The slowly growing forms contained within tissue cysts. 

Upon reactivation, the rupture of these tissue cysts releases parasites that cause intense local inflammation, microvascular blockage, and cellular necrosis. The damage is caused by both direct invasion by the parasite and the secondary pressure effects exerted on the surrounding areas of the central nervous system (CNS).

**Most common areas involved in TE:**
*   [[Basal ganglia]]
*   Corticomedullary junction
*   Brainstem
*   [[Pituitary gland]]

### Clinical Features
Patients with Toxoplasma encephalitis usually present with symptoms of a focal or diffuse neurological disease:
*   Altered mental status, confusion, and profound lethargy.
*   [[Seizures]] and coma.
*   **Focal neurologic deficits** including:
    *   Motor deficits (weakness/paralysis)
    *   Cranial nerve palsies
    *   Sensory abnormalities
    *   Visual-field loss
*   Cerebellar signs.

### Laboratory Diagnosis
Diagnosing Toxoplasma encephalitis relies heavily on neuroimaging and cerebrospinal fluid analysis, as clinical presentation overlaps with other CNS pathologies.

> [!warning] Diagram Alert
> MRI or CT scan of brain showing multiple ring-enhancing lesions in the basal ganglia or corticomedullary junction

*   **Imaging Methods:** 
    *   A Computed tomography (CT) scan or Magnetic resonance imaging (MRI) of the brain is highly diagnostic. 
    *   It typically demonstrates **multiple ring-enhancing lesions** located in the basal ganglia or at the corticomedullary junction.
*   **Cerebrospinal fluid (CSF) Analysis:**
    *   Elevated intracranial pressure.
    *   Lymphocytosis (increase in lymphocyte count).
    *   Slight increase in protein concentration and occasionally gamma globulin level.
    *   Normal glucose level.
*   **Molecular Methods:** 
    *   Polymerase chain reaction (PCR) on CSF can be employed to detect *T. gondii*-specific DNA. It is highly sensitive, specific, and useful in resource-limited settings. Real-time PCR provides rapid, quantitative results.
*   **Microscopy and Histopathology:** 
    *   Biopsy materials (from brain tissue) stained with Giemsa, PAS, or Hematoxylin and Eosin (H&E) can demonstrate the comma-shaped tachyzoites or tissue cysts filled with bradyzoites.
*   **Serology:**
    *   Tests like the Sabin-Feldman dye test, [[Enzyme-Linked Immunosorbent Assay|ELISA]], and indirect fluorescent antibody test (IFA) detect anti-*Toxoplasma* antibodies. While positive serology confirms past exposure, it cannot reliably differentiate between acute and chronic/latent infection in immunocompromised patients.

### Treatment and Prophylaxis
*   **Drug of Choice:** The standard therapy is a combination of **[[sulfadiazine]]** and **[[pyrimethamine]]**.
*   **Secondary Prophylaxis:** Because the encysted forms are not eradicated by the drugs, patients with AIDS require **lifelong secondary prophylaxis** with sulfadiazine plus pyrimethamine to prevent a relapse.
*   **Immune Reconstitution:** Initiation or optimization of antiretroviral therapy (ART) is crucial to restore the CD4+ T cell count and improve the underlying immunodeficiency.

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
