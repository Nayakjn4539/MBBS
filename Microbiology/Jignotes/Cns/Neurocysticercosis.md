---
status: pending
tags: []
subject: Microbiology
topic: Cns
up: 479
---

# Neurocysticercosis

### Etiology and Transmission
Neurocysticercosis (NCC) is considered the most common parasitic infection of the [[central nervous system]] and is the leading cause of adult-onset [[epilepsy]] globally.
*   **Causative Agent:** The larval stage of the pork tapeworm, [[Taenia solium]], known as Cysticercus cellulosae.
*   **Host:** Humans act as both the definitive host and the accidental intermediate host for the development of [[cysticercosis]].
*   **Mode of Transmission:** Ingestion of food or water contaminated with human feces containing infective Taenia solium eggs, or via autoinfection (fecal-oral route or reverse peristalsis from the intestine).

### Pathogenesis and Sites of Involvement
Following ingestion, the oncospheres hatch, penetrate the intestinal wall, and migrate via the bloodstream to lodge in the brain tissue, where they transform into cysticerci.

Based on the site of involvement, Neurocysticercosis is divided into:
1.  **Parenchymal:** Involves the brain parenchyma.
2.  **Extraparenchymal:** Involves the subarachnoid space (most common overall site), meninges, brain ventricles, and spinal cord.

**Morphological Stages of the Cyst:**
The clinical presentation is highly dependent on the morphological stage of the cyst and the corresponding [[Listeriosis#Host Immune Response|host immune response]]:
*   **Vesicular stage:** Live parasite with minimal host inflammation.
*   **Necrotic (Colloidal) stage:** Dying parasite causing an intense [[Termination of Acute Inflammatory Response|inflammatory response]] and edema.
*   **Nodular (Granulomatous) stage:** The cyst retracts and forms a nodule.
*   **Calcified stage:** Dormant, dead, and mineralized parasite.

> [!warning] Diagram Alert
> morphological stages of neurocysticercosis from vesicular to calcified stage in the brain

### Clinical Features
The clinical presentation is highly variable and depends on the number, size, location, and stage of the cysts.
*   **Seizures:** The most common manifestation (seen in ~70% of cases). NCC is a prime cause of late-onset epilepsy.
*   **Increased Intracranial Pressure (ICP):** Presents as severe headache, vomiting, and vertigo.
*   **Hydrocephalus:** The most common extraparenchymal feature, often due to obstruction by intraventricular cysts.
*   **Chronic meningitis:** Due to inflammation in the subarachnoid space.
*   **Focal neurological deficits:** Secondary to compression or infarction.
*   **Psychological disorders:** Cognitive decline and [[Vascular Dementia|dementia]].
*   **Asymptomatic NCC:** Cysts may remain dormant without eliciting apparent symptoms.

> **Mnemonic for Clinical Features of NCC:** **CHIEF**
> **C** - **C**onvulsions (Seizures)
> **H** - **H**ydrocephalus
> **I** - **I**ncreased ICP (Headache/Vomiting)
> **E** - **E**ncephalopathy (Dementia/Psychological disorders)
> **F** - **F**ocal neurological deficits

### Laboratory Diagnosis

#### 1. Radiodiagnosis (Imaging Methods)
[[Computed Tomographyscan|Computed tomography]] (CT) and [[Magnetic Resonance Imaging#Magnetic Resonance Imaging|Magnetic resonance imaging]] (MRI) are the mainstays for localizing and staging cysts.
*   **Live cysticerci:** Appear as a hypodense (low signal intensity) area with a characteristic eccentric hyperdense (high signal intensity) scolex.
*   **Acute infection:** Associated inflammation and edema present as a ring-like enhancement surrounding the cysts.
*   **CT Scan:** Superior for detecting calcified cysts (seen as hyperdense dots).
*   **MRI:** Higher contrast resolution makes cysts clearer and is superior for detecting smaller cysts and extra-parenchymal lesions.

> [!warning] Diagram Alert
> ct and mri scans of the brain comparing a live vesicular cyst with a scolex versus calcified cysticercosis lesions

#### 2. Immunodiagnosis (Serum or CSF)
*   **Antibody Detection:** 
    *   **Western blot (EITB):** Uses lentil lectin purified glycoprotein (LL-Gp) antigens of *T. solium*. Highly sensitive (98% for >3 cysts) and specific. Disadvantage: Cannot differentiate active from past infection, as antibodies persist.
    *   **ELISA:** Also utilized but generally less specific than Western blot.
*   **Antigen Detection:** 
    *   [[Enzyme-linked immunosorbent assay]] (ELISA) using [[monoclonal antibodies]] detects active antigens. Antigens disappear following treatment, making this test highly useful for monitoring treatment response.
*   **Lymphocyte Transformation Test:** Detects transformation of lymphocytes exposed to *T. solium* cyst fluid antigens.

#### 3. Del Brutto Diagnostic Criteria
Used for standardized diagnosis of NCC in endemic countries. 
*A confirmed diagnosis requires: 1 Absolute criterion OR (2 Major + 1 Minor + 1 Epidemiologic).*

| Category | Diagnostic Criteria |
| :--- | :--- |
| **Absolute Criteria** | - Histology of tissue biopsy detecting cysticerci<br>- Visualization of the parasite in the eye via fundoscopy<br>- CT/MRI demonstrating cystic lesions with characteristic scolex |
| **Major Criteria** | - CT/MRI highly suggestive of NCC<br>- Serum/CSF antibody detection by Western blot<br>- Resolution of lesions after [[Albendazole]] or [[Praziquantel]] therapy |
| **Minor Criteria** | - CT/MRI lesions compatible with NCC<br>- Clinical manifestations suggestive of NCC<br>- Serum/CSF antibody detection by [[Enzyme-Linked Immunosorbent Assay\|ELISA]]<br>- Evidence of cysticercosis outside the CNS (e.g., cigar-shaped soft-tissue calcifications) |
| **Epidemiologic Criteria** | - Residing in an endemic area<br>- Frequent travel to an endemic area<br>- History of contact with another patient with NCC |

### Treatment

#### Medical Management
*   **Antiparasitic Agents:** 
    *   **Albendazole:** Drug of choice. Dosage: 15 mg/kg/day for 8–28 days.
    *   **Praziquantel:** Alternative therapy. Dosage: 50–100 mg/kg daily in 3 divided doses for 15–30 days.
    *   *Note:* Longer courses are often necessary for multiple subarachnoid cysts.
*   **Symptomatic Treatment:**
    *   **Antiepileptic drugs:** Managed aggressively for [[seizures]].
    *   **[[Glucocorticoids]]:** High-dose steroids (e.g., [[Dexamethasone]]) are mandatory before and during antiparasitic therapy to suppress severe inflammatory reactions caused by dying cysticerci.

#### Surgical Management
*   **Ventriculoperitoneal shunting or Endoscopic surgery:** Indicated to relieve increased intracranial pressure in obstructive hydrocephalus.
*   **Direct Excision:** Indicated for ocular, spinal, and ventricular lesions, because dying cysts treated medically in these tight spaces can provoke irreversible inflammatory damage. Open craniotomy is rarely required today.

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
