---
status: pending
tags: []
subject: Microbiology
topic: Parasitic
up: 290
---
# Babesia

### Etiology and Classification
Babesia is an intraerythrocytic protozoan parasite belonging to the phylum Sporozoa (Apicomplexa). It is the causative agent of [[Babesiosis]], a tick-borne hemolytic disease that closely resembles [[malaria]].

**Species Classification (based on size):**
*   **Small Babesia species (1–2.5 µm):** Babesia microti (most common in the US), Babesia gibsoni, and Babesia rodhaini.
*   **Large Babesia species (2.5–5 µm):** Babesia divergens (mostly in Europe) and Babesia duncani.

### Transmission and Epidemiology
*   **Vector:** Transmitted by the bite of an infected hard tick of the genus Ixodes tick (the same vector responsible for transmitting [[Lyme disease]]).
*   **Reservoir Host:** Small mammals, specifically rodents (e.g., white-footed mouse) and deer.
*   **Accidental Host:** Humans.
*   **Other Modes of Transmission:** Can also be transmitted via [[Cross Matching and Principles of Blood Transfusion|blood transfusion]] or transplacentally.
*   **Epidemiology:** Highly endemic in the North Eastern United States (e.g., Nantucket Island, Massachusetts) and sporadic cases in Europe. 

### Pathogenesis
*   Unlike the malaria parasite, Babesia does NOT have an exoerythrocytic (liver) phase. 
*   The sporozoites injected by the tick bite directly invade the red blood cells (RBCs).
*   Inside the RBCs, they multiply via binary fission or budding, forming ring-like trophozoites.
*   Continuous multiplication ultimately causes erythrocyte lysis, releasing the parasites to infect other RBCs.
*   The clearance of cell debris and destroyed RBCs leads to splenomegaly and [[jaundice]].

### Clinical Features
The incubation period ranges from weeks to months. The severity of Babesiosis varies from asymptomatic to fatal.
*   **Mild to Moderate Disease:** Presents with non-specific, flu-like symptoms including fever, chills, myalgia, fatigue, and headache.
*   **Severe Disease:** Occurs primarily in immunocompromised patients (especially those with asplenia or elderly patients).
*   **Complications:** 
    *   [[Auto-immune hemolytic anemia|Hemolytic anemia]]
    *   Hepatosplenomegaly
    *   Jaundice
    *   [[Acute respiratory distress syndrome]] (ARDS)
    *   Congestive heart failure (CHF)
    *   [[Acute renal failure|Renal failure]]

### Laboratory Diagnosis

#### 1. Peripheral Blood Microscopy (Gold Standard)
*   **Specimen:** Thick and thin blood smear stained with Giemsa stain or Wright stain.
*   **Microscopic Findings:** 
    *   Parasites appear as **pear-shaped rings** inside the [[Red Cells|erythrocytes]].
    *   Pathognomonic feature: Two or four rings arranged together inside the RBC, forming the characteristic Maltese cross form (ring form in tetrad).
    
> [!warning] Diagram Alert
> Peripheral blood smear showing erythrocytes containing the characteristic tetrad "Maltese cross form" of Babesia microti

#### 2. Differentiation from Plasmodium falciparum
Because the ring forms of *Babesia* can easily be confused with the multiple ring forms of *P. falciparum*, specific distinguishing features must be observed.

| Feature | Babesia | [[Malaria\|Plasmodium falciparum]] |
| :--- | :--- | :--- |
| **Arrangement in RBC** | Maltese cross form (tetrads) can be seen | Multiple rings may be seen, but no tetrads |
| **Pigment** | Lack of hemozoin pigment | Presence of malarial pigment (hemozoin) |
| **Gametocytes** | Absent | Characteristic crescentic gametocytes |
| **Exoerythrocytic stage**| Absent (No liver involvement) | Present |

#### 3. Other Diagnostic Modalities
*   **Serology:** Indirect fluorescent antibody (IFA) test is useful for detecting past exposure or when parasitemia is too low for microscopy.
*   **Molecular Methods:** [[Molecular Diagnostics|Polymerase chain reaction]] (PCR) targeting the 18S rRNA gene is highly sensitive and useful in cases of low parasitemia.
*   **Animal Inoculation:** Intraperitoneal inoculation of patient blood into golden hamsters (highly sensitive and specific but cumbersome and not routinely done).

### Treatment
Treatment regimens depend on the species involved and the severity of the illness.

*   **Mild to Moderate Babesia microti illness:**
    *   Oral [[Atovaquone]] + Oral [[Azithromycin]] for 7–10 days.
*   **Severe Babesia microti illness:**
    *   Intravenous [[Clindamycin]] + Oral [[Quinine]] for 7–10 days. 
    *   Blood transfusion may be considered if required.
*   **Infections by B. divergens or B. duncani:**
    *   Immediate complete RBC exchange transfusion is recommended, followed by IV Clindamycin + Oral Quinine.

> **Mnemonic for Babesiosis:** **BABESIA**
> **B** – **B**ite of Ixodes tick
> **A** – **A**nemia (hemolytic)
> **B** – **B**lood smear shows tetrads
> **E** – **E**rythrocytes only (no liver stage)
> **S** – **S**plenomegaly / Severe in asplenia
> **I** – **I**ntravenous Clindamycin + Quinine (for severe cases)
> **A** – **A**tovaquone + Azithromycin (for mild cases)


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
