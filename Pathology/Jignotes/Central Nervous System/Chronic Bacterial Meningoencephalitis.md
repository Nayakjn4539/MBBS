---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1045
---

# Chronic Bacterial Meningoencephalitis

**Chronic bacterial meningoencephalitis** is a prolonged inflammatory process involving the meninges and the underlying brain parenchyma. It is typically characterized by an insidious onset, a progressively worsening clinical course, and granulomatous or dense mononuclear infiltrates. The most significant causative agents include *[[Mycobacterium tuberculosis]]*, *[[Treponema pallidum]]*, and *[[Borrelia burgdorferi]]*. 

---

#### 1. Tuberculous Meningoencephalitis
This is a severe form of extrapulmonary tuberculosis affecting the central nervous system, most commonly observed in children and immunocompromised adults (e.g., those with [[HIV  AIDS|HIV/AIDS]]).

*   **Pathogenesis:** Usually occurs via hematogenous dissemination from a primary pulmonary lesion ([[miliary tuberculosis]]) or through direct extension from an adjacent bony focus, such as tuberculosis of the vertebral body (Pott disease).
*   **Gross Pathology:**
    *   The subarachnoid space is filled with a thick, gelatinous, and fibrinous exudate.
    *   The exudate is characteristically most abundant at the base of the brain (basal meningitis) and within the sulci.
    *   Tiny, 1–2 mm whitish nodules (tubercles) may be visible on the meningeal surface, frequently adjacent to blood vessels.
*   **Microscopic Features:**
    *   The meningeal exudate consists of [[lymphocytes]], plasma cells, and [[macrophages]].
    *   Formation of classical tuberculous granulomas containing central caseation necrosis, surrounded by epithelioid cells and multinucleated Langhans giant cells.
    *   *Mycobacterium tuberculosis* bacilli can be demonstrated within the macrophages or necrotic debris using [[National Tuberculosis Elimination Program|Ziehl-Neelsen stain]] (staining as acid-fast bacilli) or auramine-rhodamine fluorescent stain.
*   **Complications:**
    *   **[[Hydrocephalus]]:** Dense fibrous adhesions form in the subarachnoid space in later stages, obstructing the flow of [[cerebrospinal fluid]] and leading to communicating hydrocephalus or obstructive hydrocephalus.
    *   **Cerebral infarction:** The inflammatory exudate can engulf local blood vessels, leading to obliterative endarteritis and subsequent ischemic infarction of the underlying brain parenchyma.

> [!warning] Diagram Alert
> Gross photograph comparing a normal brain base to one with thick, gelatinous basal exudate characteristic of tuberculous meningitis, accompanied by a micrograph showing a caseating granuloma with a Langhans giant cell.

---

#### 2. Neurosyphilis
Neurosyphilis is a manifestation of the tertiary stage of [[syphilis]], caused by the spirochete *Treponema pallidum*. It occurs in approximately 10% of untreated patients and presents in several distinct clinicopathologic patterns:

*   **Meningovascular Syphilis:**
    *   Involves chronic meningitis localized primarily to the base of the brain, cerebral convexities, and spinal leptomeninges.
    *   **Microscopy:** Characterized by obliterative endarteritis (also known as Heubner arteritis) featuring intense perivascular inflammation composed predominantly of plasma cells and lymphocytes. This vascular narrowing can cause focal cerebral ischemia.
*   **Paretic Neurosyphilis (General Paresis of the Insane):**
    *   Involves direct spirochetal invasion of the brain parenchyma, leading to a widespread [[Rabies|encephalitis]].
    *   **Microscopy:** Diffuse loss of neurons, reactive astrogliosis, and marked proliferation of microglia (which appear as elongated "rod cells"). 
    *   Clinically manifests as progressive [[Vascular Dementia|dementia]], mood disturbances, and delusions of grandeur.
*   **[[Tabes Dorsalis]]:**
    *   Involves the spinal cord rather than the brain.
    *   **Pathology:** Progressive demyelination and degeneration of the posterior columns and dorsal roots of the spinal cord.
    *   **Clinical:** Patients present with locomotor ataxia, loss of proprioception, loss of pain sensation (leading to joint damage known as Charcot joints), and absent deep tendon reflexes.
*   **Gummatous Neurosyphilis:**
    *   Presents as space-occupying solitary or multiple focal lesions called syphilitic gummas.
    *   **Microscopy:** A central area of coagulative necrosis surrounded by plump, palisading macrophages, [[Scleroderma|fibroblasts]], and a dense cuff of plasma cells.

> **Mnemonic for Neurosyphilis Patterns:**
> **M**ad **P**atients **T**olerate **G**ummas
> **M**eningovascular syphilis
> **P**aretic neurosyphilis
> **T**abes dorsalis
> **G**ummatous neurosyphilis

---

#### 3. Neuroborreliosis (Lyme Disease)
Caused by the spirochete *Borrelia burgdorferi* and transmitted by the bite of an infected Ixodes tick. Neurologic involvement typically occurs in the early disseminated or late stages of the disease.

*   **Clinical Features:** Often presents with aseptic meningitis, facial nerve palsy (frequently bilateral), and mild [[Urea Cycle|encephalopathy]] or polyneuropathies.
*   **Microscopy:** Brain biopsies (though rarely performed for this condition) show focal proliferation of microglia with scattered spirochete organisms.

---

#### Cerebrospinal Fluid (CSF) Profile in Chronic Bacterial Meningitis

Diagnostic lumbar punctures yield a characteristic CSF profile that helps differentiate chronic bacterial infections from acute pyogenic or viral etiologies.

| **Parameter** | **Findings in Chronic Bacterial Meningitis (e.g., TB)** |
| :--- | :--- |
| **Gross Appearance** | Clear to slightly turbid; may form a delicate fibrin web (cobweb coagulum) upon standing. |
| **CSF Pressure** | Elevated (often >300 mm of water). |
| **Cell Count** | Mononuclear pleocytosis (100–1000 cells/μl), predominantly lymphocytes and macrophages. |
| **Protein** | Raised (often >50 mg/dL, sometimes markedly elevated). |
| **Glucose** | Reduced (usually <40 mg/dL). |
| **Bacteriology** | *Mycobacterium tuberculosis* may be found on centrifuged deposits using AFB stain, though culture or [[Recombinant DNA technology and polymerase chain reaction\|polymerase chain reaction]] (PCR) is often required due to low bacterial load. |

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
