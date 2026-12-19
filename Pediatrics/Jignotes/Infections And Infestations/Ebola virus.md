---
status: pending
tags: []
subject: Pediatrics
topic: Infections And Infestations
up: 216
---

# Ebola virus

*Please note: The detailed information regarding the Ebola virus provided below is drawn from external medical knowledge, as the provided sources only mention it broadly as a cause of [[viral hemorrhagic fever]] and list its chapter headings (Etiology, Epidemiology, Clinical Manifestations, Diagnosis, Treatment, Prevention) without providing the actual text. You may want to independently verify this external information.*

### Ebola Virus Disease (EVD)

#### Etiology and Virology
*   **Family:** Filoviridae
*   **Genus:** Ebolavirus
*   **Viral Structure:** It is an enveloped, non-segmented, negative-sense, single-stranded RNA virus.
*   **Important Species:** There are several recognized species, with the *Zaire ebolavirus* being the most virulent and responsible for the largest outbreaks. Other species include *Sudan ebolavirus*, *Bundibugyo ebolavirus*, *Taï Forest ebolavirus*, and *Reston ebolavirus* (which typically does not cause severe disease in humans).

#### Epidemiology and Transmission
*   **Natural Reservoir:** Fruit bats (particularly of the Pteropodidae family) are considered the primary natural reservoir. 
*   **Animal-to-Human Transmission:** Infection occurs through close contact with the blood, secretions, organs, or other bodily fluids of infected animals (e.g., chimpanzees, gorillas, fruit bats, monkeys, forest antelopes) found ill or dead in the rainforest.
*   **Human-to-Human Transmission:** 
    *   Spreads via direct contact (through broken skin or mucous membranes) with the [[blood]], vomit, feces, [[sweat]], or semen of a person who is sick with or has died from EVD.
    *   Contact with objects (fomites) contaminated with these fluids (e.g., needles, syringes, soiled clothing).
*   **Nosocomial Infection:** High risk for healthcare workers; strict adherence to barrier nursing and comprehensive personal protective equipment (PPE) is mandatory.

#### Pathogenesis
*   The virus primarily targets [[macrophages]], [[monocytes]], and [[dendritic cells]], leading to rapid viral replication and systemic dissemination.
*   Infected immune cells release massive amounts of pro-inflammatory cytokines (often referred to as a "cytokine storm"), triggering profound systemic inflammation.
*   The virus directly infects [[Mechanisms maintining Fluidity of Blood|endothelial cells]], leading to loss of vascular integrity and increased capillary permeability.
*   Hepatic injury decreases the synthesis of clotting factors. This, combined with endothelial damage and platelet consumption, precipitates disseminated intravascular coagulation (DIC), leading to the characteristic hemorrhagic manifestations.

#### Clinical Manifestations
*   **Incubation Period:** Ranges from 2 to 21 days (typically 8 to 10 days). Patients are *not* infectious until they develop symptoms.
*   **Early Phase (Days 1-3):** Abrupt onset of high [[fever]], severe myalgia, profound asthenia, headache, and sore throat.
*   **Gastrointestinal Phase (Days 3-7):** Severe watery [[Epidemiology & control of acute diarrheal disease|diarrhea]], nausea, vomiting, and abdominal pain. This phase leads to extreme intravascular volume depletion and severe electrolyte imbalances.
*   **Hemorrhagic Phase (Days 5-7+):** Occurs in a subset of patients. Features include oozing from venipuncture sites, [[Vitamin K|epistaxis]], [[hematemesis]], melena, conjunctival hemorrhage, and generalized petechiae/ecchymoses.
*   **Late Phase/Complications:** Progression to profound [[hypovolemic shock]], multiorgan dysfunction syndrome (MODS), [[acute kidney injury]], and frequently death.

#### Diagnosis
*   **Gold Standard:** Detection of viral RNA using reverse transcriptase-polymerase chain reaction (RT-PCR) from blood or other bodily fluids.
*   **Serology:** [[Enzyme-linked immunosorbent assay]] (ELISA) to detect specific IgM and IgG antibodies (useful later in the disease course or for retrospective diagnosis).
*   **Antigen Detection:** Rapid diagnostic tests detecting viral antigens are used for quick triage in outbreak settings.
*   **Laboratory Abnormalities:**
    *   Profound [[leukopenia]] and [[Drug Induced Thrombocytopenia|thrombocytopenia]].
    *   Elevated liver transaminases (typically AST > ALT).
    *   Elevated blood urea nitrogen (BUN) and [[Routine urine analysis|creatinine]] indicating renal impairment.
    *   Prolonged [[Abnormalities of Coagulation|prothrombin time]] (PT) and activated partial thromboplastin time (aPTT) with elevated fibrin degradation products (features of DIC).

> [!warning] Diagram Alert
> Algorithm for the triage, isolation, and laboratory diagnosis of a patient presenting with suspected viral hemorrhagic fever

#### Treatment and Management
| Modality | Description |
| :--- | :--- |
| **Isolation** | Immediate admission to a specialized isolation unit with strict infection prevention and control (IPC) protocols. |
| **Supportive Care** | The cornerstone of management. Includes aggressive intravenous fluid resuscitation, correction of electrolyte abnormalities (especially potassium and magnesium), and oxygen therapy. |
| **Specific Therapy** | Monoclonal antibody treatments (e.g., Inmazeb and Ebanga) have been approved and show significant efficacy against the *Zaire ebolavirus* species if administered early. |
| **Hemodynamic Support** | Use of vasopressors for shock and management of secondary bacterial infections with broad-spectrum antibiotics. |
| **Hematologic Support** | Transfusion of [[Blood\|fresh frozen plasma]] (FFP), packed red blood cells, or [[platelets]] may be required for severe coagulopathy and active bleeding. |

#### Prevention
*   **Infection Control:** Strict isolation, use of comprehensive PPE, and safe sterilization/disposal of needles and equipment.
*   **Community Measures:** Safe and dignified burial practices, contact tracing, and community education regarding transmission risks.
*   **Vaccination:** The rVSV-ZEBOV vaccine (Ervebo) is a live, attenuated vaccine approved for the prevention of EVD caused by the *Zaire ebolavirus* species. It is highly effective and used widely in ring vaccination strategies during outbreaks.

#### Mnemonic for Clinical Features
**EBOLA**
*   **E** - Emesis and Enteric symptoms (severe diarrhea/vomiting)
*   **B** - Bleeding (hemorrhage from mucosal sites)
*   **O** - Organ failure (hepatic and renal)
*   **L** - Leukopenia and Low platelets
*   **A** - Asthenia and Aches (profound weakness and severe myalgia)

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
