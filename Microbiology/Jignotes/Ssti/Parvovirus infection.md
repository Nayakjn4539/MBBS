---
status: pending
tags: []
subject: Microbiology
topic: Ssti
up: 581
---

# Parvovirus infection

### Parvoviridae Family and Parvovirus B19

The family [[Parvoviridae]] contains the smallest known DNA viruses. The most clinically significant human pathogen in this group is [[Parvovirus infection|Parvovirus B19]], which belongs to the autonomous parvoviruses (capable of independent replication, unlike adeno-associated viruses which require a helper virus like [[Adenovirus]]). 

#### General Characteristics of Parvoviruses
Parvoviruses possess unique structural and genetic features that are highly tested in medical examinations. 

| Feature | Characteristic Description |
| :--- | :--- |
| **Genome** | Linear, single-stranded DNA (ssDNA). *Exam Note: This is the ONLY DNA virus family with a single-stranded genome.* |
| **Size** | 18–26 nm (Smallest DNA viruses) |
| **Symmetry** | Icosahedral capsid |
| **Envelope** | Non-enveloped (naked virus) |
| **Replication Site** | Host cell [[nucleus]] |

> [!warning] Diagram Alert
> structure of parvovirus showing nonenveloped icosahedral capsid containing linear single stranded dna

#### Pathogenesis and Viral Replication
The replication cycle of Parvovirus B19 is intimately tied to the host's cellular machinery. 
*   **Cellular Tropism:** The virus specifically targets and infects mitotically active erythroid progenitor cells in the bone marrow.
*   **Viral Receptor:** The virus gains entry by binding to the blood group P antigen (globoside) located on the surface of erythrocytes and their precursors.
*   **Replication Requirement:** Because the viral genome is so small, it does not encode its own polymerase. It strictly requires host cells that are actively progressing through the mitotic cycle (specifically the S phase) to synthesize a double-stranded DNA intermediate from its ssDNA genome before transcription can occur.
*   **Mechanism of Damage:** Viral replication leads to cell death (cytolysis) of erythroid precursors, causing a temporary halt in [[Hemoglobin|erythrocyte]] production.

#### Transmission
*   **Respiratory Route:** Primarily transmitted via infected respiratory droplets (most common).
*   **Vertical Transmission:** Transplacental passage from an infected mother to the fetus.
*   **Bloodborne:** Rarely transmitted via contaminated blood transfusions or blood products.

---

### Clinical Manifestations of Parvovirus B19

The clinical presentation of Parvovirus B19 infection varies drastically depending on the age and immune/hematologic status of the host.

| Patient Population | Clinical Syndrome | Key Features |
| :--- | :--- | :--- |
| **Healthy Children** | [[Erythema infectiosum]] (Fifth disease) | Fever, coryza, followed by a characteristic "slapped cheek" facial rash. The rash later spreads to the trunk/extremities as a lacy, reticular, maculopapular exanthem. |
| **Healthy Adults** | Acute polyarthritis / arthralgia | Symmetrical joint pain often involving the hands, wrists, knees, and ankles. May occur with or without a rash. |
| **Patients with Hemolytic Anemias (e.g., [[Sickle cell disease]], Spherocytosis)** | Transient aplastic crisis | Severe, acute drop in hemoglobin due to the virus halting RBC production in a patient whose RBCs already have a short lifespan. Requires immediate medical intervention. |
| **Immunocompromised Patients (e.g., HIV/AIDS, transplant recipients)** | [[Pure red cell aplasia]] | Chronic, severe anemia due to persistent viral replication and continuous destruction of RBC precursors. |
| **Fetuses (Pregnant Women)** | Non-immune Hydrops fetalis | Severe fetal anemia leading to congestive heart failure, generalized massive edema, and potentially fetal death or miscarriage. |

> [!warning] Diagram Alert
> young child displaying the characteristic bright red slapped cheek appearance of erythema infectiosum

> **Mnemonic for Parvovirus B19 Clinical Presentations:**
> Remember the **"5 A's of Parvo B19 (Fifth Disease)"**:
> *   **A**plastic crisis (in sickle cell patients)
> *   **A**rthritis / **A**rthralgias (in adults)
> *   **A**nemia (pure red cell aplasia in immunocompromised)
> *   **A**bortion / **A**nascara (Hydrops fetalis in pregnancy)
> *   **A**ppearance of "slapped cheeks" (Erythema infectiosum in children)

---

### Laboratory Diagnosis

Diagnosis is largely heavily reliant on serology and molecular techniques, as the virus cannot be routinely cultured using standard laboratory media.

*   **Serology (Antibody Detection):**
    *   **IgM antibodies:** Indicate a recent or acute infection. Present during the acute phase of Erythema infectiosum and Transient aplastic crisis.
    *   **IgG antibodies:** Indicate past exposure and lifelong immunity.
*   **Molecular Diagnostics:**
    *   **[[Molecular Diagnostics|Polymerase chain reaction]] (PCR):** Used to detect viral DNA. This is the *gold standard* and most sensitive test for diagnosing fetal infection (testing [[amniotic fluid]]), and for diagnosing Pure red cell aplasia in immunocompromised patients who cannot mount a reliable antibody response.
*   **Histopathology:**
    *   Bone marrow biopsy may show giant pronormoblasts with prominent viral [[Pathogenesis of Viral Infections#Inclusion Bodies|inclusion bodies]].
*   **Viral Culture:**
    *   Not routinely performed because the virus requires extremely specific, mitotically active erythroid cells to grow.

### Treatment and Prevention

There is no specific antiviral therapy available for Parvovirus B19. Management is entirely supportive.

1.  **Healthy Individuals:** Symptomatic treatment (e.g., NSAIDs for arthralgia and fever). The disease is usually self-limiting.
2.  **Patients with Aplastic Crisis:** Prompt blood transfusions are critical to restore hemoglobin levels until the bone marrow recovers.
3.  **Immunocompromised Patients:** Administration of intravenous immunoglobulins (IVIG) provides passive immunity and helps clear the viremia.
4.  **Fetal Infection:** Intrauterine blood transfusions can be life-saving for a fetus developing Hydrops fetalis.
5.  **Prevention:** No human vaccine is currently available. Standard infection control practices (handwashing, isolation of aplastic crisis patients who shed massive amounts of virus) are recommended.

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
