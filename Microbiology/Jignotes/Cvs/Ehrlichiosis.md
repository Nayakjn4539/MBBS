---
status: pending
tags: []
subject: Microbiology
topic: Cvs
up: 488
---

# Ehrlichiosis

### Overview of Ehrlichiosis and Anaplasmosis

Ehrlichiosis and Anaplasmosis are acute, febrile, tick-borne diseases caused by obligate intracellular bacteria belonging to the family Anaplasmataceae. These organisms are structurally similar to Rickettsia but possess a unique tropism: they specifically parasitize human white blood cells (leukocytes) rather than the endothelial cells of capillaries. 

The two major clinical syndromes in this group are:
1. **Human Monocytic Ehrlichiosis (HME)**
2. **Human Granulocytic Anaplasmosis (HGA)**

---

### Etiology and Epidemiology

The transmission of these pathogens occurs primarily via arthropod vectors, specifically ticks, which inject the bacteria during a blood meal. They are maintained in nature through zoonotic reservoirs.

| Feature | Human Monocytic Ehrlichiosis (HME) | Human Granulocytic Anaplasmosis (HGA) |
| :--- | :--- | :--- |
| **Causative Agent** | *Ehrlichia chaffeensis* | *Anaplasma phagocytophilum* |
| **Target Host Cell** | [[Monocytes]] and [[Macrophages]] | [[Leukocyte Classification#Neutrophils\|Neutrophils]] (Granulocytes) |
| **Tick Vector** | Lone Star tick (*Amblyomma americanum*), | Deer tick (*Ixodes scapularis*) and Dog tick |
| **Animal Reservoir** | White-tailed deer, rarely dogs | Mice, squirrels, white-tailed deer |

*(Note: Another related condition, Human ewingii ehrlichiosis, is caused by *Ehrlichia ewingii* and also targets neutrophils, sharing the same vector and reservoir as HME.)*

---

### Pathogenesis and Intracellular Life Cycle

These bacteria employ a unique strategy to evade the host immune system by hiding inside the very cells designed to destroy them (phagocytes).

1. **Cellular Entry:** Following a tick bite, the bacteria enter the bloodstream and are phagocytosed by target leukocytes (monocytes or neutrophils).
2. **Vacuolar Survival:** They reside exclusively inside host-derived cytoplasmic vacuoles (phagosomes) and resist lysosomal degradation.
3. **Multiplication Stages:** Inside the vacuole, the bacteria undergo three developmental stages:
   *   **Elementary body:** The infectious, non-replicating form.
   *   **Initial body:** The larger, replicating form.
   *   **[[Morula]]:** A characteristic, mulberry-like inclusion body formed by a mass of multiplying bacteria within the leukocyte. 

> [!warning] Diagram Alert
> peripheral blood smear showing a monocyte containing a mulberry-like inclusion body known as a morula

---

### Clinical Manifestations

The clinical presentation of HME and HGA is remarkably similar and frequently non-specific, often mimicking a viral mononucleosis-like illness. 

*   **Common Symptoms:** High-grade fever, chills, intense headache, myalgia (muscle pain), and arthralgia (joint pain).
*   **Gastrointestinal Symptoms:** Nausea is often present in HME, but is rare in HGA.
*   **Rash:** Unlike [[Rocky Mountain spotted fever]], a rash is less common in Ehrlichiosis and Anaplasmosis.
*   **Laboratory Abnormalities:** The classic laboratory triad includes:
    1.  **[[Leukopenia]]** (low white blood cell count).
    2.  **Thrombocytopenia** (low platelet count).
    3.  **Elevated liver enzymes** (transaminitis).

---

### Laboratory Diagnosis

Because symptoms are non-specific, laboratory confirmation is essential, relying on microscopy, molecular techniques, and serology.

*   **Peripheral Blood Smear:** 
    *   Examination of a Giemsa-stained or Wright-stained peripheral blood film can reveal characteristic morulae inside neutrophils or monocytes. 
    *   This is seen in 20-75% of cases during acute illness but is highly specific when identified.
*   **Molecular Methods:** 
    *   [[Molecular Diagnostics|Polymerase chain reaction]] (PCR) amplifying the 16S rRNA gene or Omp genes is highly sensitive and is the diagnostic test of choice during the acute phase.
*   **Serology:** 
    *   Antibody assays (such as Indirect immunofluorescence or [[Enzyme-Linked Immunosorbent Assay|ELISA]]) are useful, often demonstrating a four-fold rise in antibody titers between acute and convalescent sera.

---

### Treatment

*   **Drug of Choice:** [[Doxycycline]] is the first-line and highly effective treatment for both Ehrlichiosis and Anaplasmosis.
*   Therapy should be initiated immediately upon clinical suspicion and should not be delayed while awaiting laboratory confirmation.

---

### Helpful Mnemonics

**MEGA** (To remember the organism and its target cell)
*   **M**onocytic = **E**hrlichia (*Ehrlichia chaffeensis* infects Monocytes)
*   **G**ranulocytic = **A**naplasma (*Anaplasma phagocytophilum* infects Granulocytes/Neutrophils)

**Ehrlichia Labs: L.T.E.**
*   **L**eukopenia
*   **T**hrombocytopenia
*   **E**levated liver enzymes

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
