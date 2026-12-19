---
status: pending
tags: []
subject: Pathology
topic: Latent Viral Infections
up: 271
---

# Cytomegalovirus infections

### Cytomegalovirus (CMV) Infections

[[Cytomegalovirus#Cytomegalovirus|Cytomegalovirus]] (CMV) is an important beta-group herpesvirus capable of establishing persistent latent infections in human hosts. Its clinical manifestations range from asymptomatic carriage in healthy individuals to life-threatening systemic diseases in neonates and immunocompromised patients.

#### Etiopathogenesis and Latency
*   **Viral Category:** CMV belongs to the family *Herpesviridae* (specifically the β-group).
*   **Site of Latency:** The virus primarily establishes latent infection within [[monocytes]] and their bone marrow progenitors. 
*   **Reactivation:** The latent virus is reactivated under conditions of immunosuppression, particularly when [[cellular immunity]] is depressed (e.g., in [[acquired immunodeficiency syndrome]] (AIDS), or following [[organ transplantation]] and [[immunosuppressive therapy]]). 

#### Clinical Spectrum of Disease
The manifestations of Cytomegalovirus are heavily dependent on the age and immune status of the host:

| Host Immune Status | Typical Clinical Presentation |
| :--- | :--- |
| **Healthy Adults/Children** | Nearly always asymptomatic. Can occasionally cause a mononucleosis-like syndrome characterized by fever, malaise, and atypical lymphocytosis. |
| **Immunocompromised Patients** | Devastating systemic infections. Frequently affects the lungs (pneumonitis), gastrointestinal tract (colitis), and central nervous system (CNS), often causing vasculopathy and neurocognitive impairment. |
| **Neonates** | Congenital infection can lead to fulminant cytomegalic inclusion disease, presenting with widespread visceral necrosis, generalized lymphadenopathy, splenomegaly, and central nervous system involvement. |

#### Morphological Features (Pathology)
The hallmark of a CMV infection is the striking morphological transformation of the infected host cells, resulting in prominent cellular enlargement (cytomegaly). 

*   **Cellular and Nuclear Gigantism:** Both the entire cell and its nucleus become markedly enlarged.
*   **Inclusion Bodies:** The infected cell characteristically contains a large, deeply basophilic or pink-purple intranuclear inclusion that pushes the host cell chromatin to the nuclear periphery. 
*   **"Owl's Eye" Appearance:** The prominent inclusion is surrounded by a prominent clear halo, giving the cell a classic **Owl's eye inclusion** appearance. Intracytoplasmic inclusions may also be seen.

> [!warning] Diagram Alert
> Microscopic illustration comparing a normal cell with a CMV-infected cell, highlighting cellular gigantism, the large basophilic intranuclear inclusion, the clear perinuclear halo, and the marginalized host chromatin (Owl's eye appearance)

#### Organ-Specific Pathology in Disseminated CMV
In immunocompromised hosts (such as patients with HIV/AIDS or transplant recipients), the virus aggressively targets specific organs:

*   **Lungs (CMV Pneumonitis):**
    *   Features an interstitial mononuclear infiltrate accompanied by focal areas of [[Tissue Necrosis|necrosis]].
    *   Classic enlarged cells with viral inclusions are seen within the alveolar lining or interstitial spaces. 
    *   Can progress to life-threatening [[acute respiratory distress syndrome]] (ARDS).
*   **Gastrointestinal Tract (CMV Colitis):**
    *   Results in widespread intestinal necrosis and ulceration.
    *   May lead to the formation of pseudomembranes over the mucosa.
    *   Clinically presents as debilitating, severe diarrhea.
*   **Central Nervous System:**
    *   Associated with neurocognitive impairments and vasculopathy.
    *   Accumulation of terminally differentiated αβ T cells, γδ T cells, and natural killer (NK) cells.

#### Laboratory Diagnosis
The diagnosis of CMV infection relies on a combination of histological, serological, and molecular techniques:
1.  **Histopathology/Cytology:** Direct demonstration of the characteristic Owl's eye inclusions in tissue biopsies, sputum cytology, or bronchoalveolar lavage (BAL) fluid.
2.  **Molecular Methods:** [[Molecular Diagnostics|Polymerase chain reaction]] (PCR) for the detection of CMV DNA. **Quantitative PCR** is exceptionally valuable and has revolutionized the monitoring of viral load in transplant recipients.
3.  **Serology:** Detection of a rising antiviral antibody titer (IgM and IgG).
4.  **Culture:** Viral culture from bodily fluids or tissue specimens (though slower than PCR).

> **Mnemonic for CMV features:**
> **C** - **C**ytomegaly / **C**olitis / **C**ongenital infection
> **M** - **M**ononucleosis-like syndrome / **M**onocyte latency
> **V** - **V**isualized as "Owl's eye" inclusions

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
