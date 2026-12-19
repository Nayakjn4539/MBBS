---
status: pending
tags: []
subject: Microbiology
topic: Bacteriology
up: 161
---

# Borrelia Burgdorferi

### General Characteristics and Morphology

Borrelia burgdorferi is a pathogen belonging to the group of spirochetes, which are long, slender, flexible, and undulating Gram-negative bacilli characterized by a distinct corkscrew or helical shape. 

*   **Microscopy:** It stains poorly with conventional Gram stain and is best visualized using a dark ground microscope, [[phase contrast microscope]], or via silver impregnation stains. It can also be seen in peripheral blood smears using a Wright stain or Giemsa stain.
*   **Structure:** It possesses multiple endoflagella that are thought to be responsible for its characteristic corkscrew motility. 
*   **Genetics and Envelope:** It possesses a unique genome composed of a linear chromosome and a series of circular and linear plasmids. Uniquely for a Gram-negative organism, its outer sheath does not contain lipopolysaccharide (endotoxin).

> [!warning] Diagram Alert
> Microscopic schematic of Borrelia burgdorferi showing its helical corkscrew shape and multiple endoflagella

### Epidemiology and Transmission

Borrelia burgdorferi is the causative agent of [[Lyme disease]] (Lyme borreliosis), the most common arthropod-transmitted disease in the United States.

*   **Vector:** The infection is transmitted to humans by the bite of a small hard tick belonging to the genus [[Ticks|Ixodes]]. The tick must remain attached for at least 24 hours to deliver an infectious dose of the bacteria.
*   **Reservoirs and Hosts:** Mice and other small rodents serve as the primary reservoirs for the spirochete. Deer and other mammals serve as host for the ticks. 
*   **Transmission:** Humans are accidental hosts; the disease is not spread from person to person. 
*   **Genomospecies:** Lyme disease is caused by three distinct genomospecies collectively referred to as Borrelia burgdorferi sensu lato. These include Borrelia burgdorferi sensu stricto (predominant in North America), as well as Borrelia garinii and Borrelia afzelii (predominant in Europe and Asia).

### Clinical Manifestations: Lyme Disease

The clinical progression of Lyme disease generally occurs in three distinct phases.

| Disease Stage | Timeframe | Clinical Features |
| :--- | :--- | :--- |
| **Early Localized Infection** | Days to weeks | Characterized by a localized, expanding red skin lesion with central clearing known as erythema migrans (a target or bull's-eye rash). |
| **Early Disseminated Infection** | Weeks to months | Systemic manifestations occur as the bacteria disseminate. Involves the central nervous system (e.g., aseptic meningitis, facial palsy) and cardiovascular system (e.g., [[myocarditis]], heart block). |
| **Late Disseminated Infection** | Months to years | Manifests primarily as [[Lyme arthritis]]. European variants (*B. garinii*, *B. afzelii*) are associated with different late-stage symptoms, including acrodermatitis chronica atrophicans. |

*Note: Some patients may present with chronic fatigue and neurocognitive manifestations even after treatment, a condition referred to as Post-Lyme syndrome.*

> [!warning] Diagram Alert
> Photograph illustrating the characteristic erythema migrans target rash on the skin of a patient

> **Mnemonic for Lyme Disease Complications:** **BAKE**
> *   **B**ell's palsy (facial nerve palsy)
> *   **A**rthritis (Lyme arthritis)
> *   **K**ardiac block (cardiovascular lesions)
> *   **E**rythema migrans (bull's-eye rash)

### Laboratory Diagnosis

Diagnosing Lyme disease typically relies on the presence of the characteristic clinical picture combined with serological confirmation.

*   **Culture:** Cultivation is possible but difficult and time-consuming, taking 6 to 8 weeks to yield growth. It requires a special complex medium known as BSK medium (Barbour-Stoenner-Kelly medium). Cultures are incubated at 34°C and examined weekly under a [[dark field microscope]].
*   **Serology (Antibody Detection):** This is the most common diagnostic approach. A **Two-test approach** is strictly recommended by the CDC:
    1.  Initial screening utilizing an [[Enzyme-Linked Immunosorbent Assay|ELISA]].
    2.  If positive, confirmation is made using a Western blot. 
    *   *Antibody Kinetics:* In the first month, both [[IgM]] and [[IgG]] are detected; as the disease progresses, the IgG response predominates. A fourfold rise in antibody titers spaced 2-3 weeks apart is considered highly significant to rule out false positives.
*   **Molecular Methods:** [[Molecular Diagnostics|Polymerase chain reaction]] (PCR) targeting specific DNA sequences is superior to culture for detecting the organism in joint fluid, but its sensitivity is poor for testing blood or urine.
*   **Fluid Analysis:** Joint fluid typically shows elevated polymorphonuclear cells, whereas [[cerebrospinal fluid]] examination typically reveals lymphocytosis.

### Treatment 

Antimicrobial therapy is highly effective, especially when initiated early. The choice of drug and duration of treatment depend on the clinical stage of the disease:

*   **Early and Localized Stages:** Oral [[doxycycline]] is the primary drug of choice. Treatment is usually given for 14 days for localized skin infection, 21 days for early disseminated infection, and 30 to 60 days for Lyme arthritis.
*   **Pediatric Patients:** Oral [[amoxicillin]] is the preferred alternative for children.
*   **Neurologic/Cardiovascular Involvement:** Intravenous ceftriaxone is indicated for 14 to 28 days for patients with CNS or severe cardiovascular infections.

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
