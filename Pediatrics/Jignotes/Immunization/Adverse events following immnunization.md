---
status: pending
tags: []
subject: Pediatrics
topic: Immunization
up: 183
---

# Adverse events following immnunization

### [[Adverse Events Following Immunization]] ([[Adverse events following immnunization|AEFI]])

#### Definition
An AEFI is defined as any untoward medical occurrence that follows immunization and does not necessarily have a causal relationship with the usage of the vaccine.

#### Categories of AEFI
The [[World Health Organization#World Health Organization|World Health Organization]] ([[WHO]]) categorizes AEFI into five distinct groups:
1. **Vaccine product-related reaction**: Precipitated or caused by one or more of the inherent properties of the vaccine (e.g., extensive limb swelling after DTaP).
2. **Vaccine quality defect-related reaction**: Occurs due to one or more quality defects in the vaccine product, including its administration device, as provided by the manufacturer.
3. **[[Adverse Events Following Immunization\|Immunization error-related reaction]]**: Caused by inappropriate vaccine handling, prescribing, or administration (e.g., transmission of infection due to a contaminated multidose vial).
4. **Immunization anxiety-related reaction**: Arising from anxiety about the immunization process (e.g., vasovagal syncope).
5. **Coincidental event**: An event caused by something other than the vaccine but coincidentally follows [[Rubella and CRS#Vaccination|vaccination]] (e.g., an underlying illness presenting at the same time).

*Mnemonic to remember AEFI Categories:* **P**lease **Q**uietly **E**valuate **A**ll **C**ases (**P**roduct, **Q**uality, **E**rror, **A**nxiety, **C**oincidental).

#### Criteria for Serious AEFI
An adverse event is classified as a **serious AEFI** if it results in any of the following outcomes:
*   Results in death.
*   Is life-threatening.
*   Requires in-patient hospitalization or prolongation of existing hospitalization.
*   Results in persistent or significant disability or incapacity.
*   Is a congenital anomaly or birth defect.
*   Requires intervention to prevent permanent impairment or damage.

> [!warning] Diagram Alert
> Flowchart detailing the reporting and investigation process of a suspected serious AEFI, tracing from the peripheral health center to the WHO-accredited laboratories and national expert review committees.

#### Vaccine-Specific Adverse Events

| Vaccine | Common Adverse Events | Rare/Severe Adverse Events |
| :--- | :--- | :--- |
| **[[DPT vaccine]] (Whole cell or Acellular)** | [[Fever]] of short duration, local reaction (swelling, pain, soreness), irritability. | Seizure, [[Urea Cycle\|encephalopathy]], [[anaphylaxis]], shock-like state (hypotonic hyporesponsive episode), inconsolable crying (>3 hours), hyperpyrexia (≥105°F). |
| **Measles vaccine / MMR vaccine / MR vaccine** | Mild measles-like illness (fever and mild rash appearing ~7 days post-vaccination), transient rash. | Anaphylaxis, [[Toxic shock syndrome]] (due to Staphylococcus contamination from immunization error), [[Drug Induced Thrombocytopenia\|thrombocytopenia]], arthralgia. |
| **[[Poliomyelitis\|Oral Polio Vaccine]] ([[OPV]])** | Generally no major side effects. | Vaccine-associated paralytic poliomyelitis (VAPP). |
| **[[BCG vaccine]]** | Typical site reaction: 5 mm wheal → papule in 2-3 weeks → increases to 4-8 mm by 5-6 weeks → heals with ulceration and scar formation in 6-12 weeks. | Local abscess, disseminated Mycobacterium bovis infection. |
| **[[Typhoid vaccine]]** | Fever of short duration, local reaction. | Rarely reported severe events. |
| **Tetanus toxoid (TT)** | Fever, local reaction. | [[Guillain-Barré Syndrome - Acute Inflammatory Demyelinating Polyneuropathy\|Guillain-Barré syndrome]] (rare). |
| **[[Varicella vaccine]]** | Transient rash. | Rarely reported severe events. |

#### Management of Common AEFIs
*   **Post-immunization pyrexia**:
    *   Fever often indicates that the vaccine is working and establishing an immune response.
    *   If pyrexia develops, the infant can be given a dose of [[paracetamol]]. If necessary, a second dose can be given 6 hours later. [[Ibuprofen]] may be used if paracetamol is unsuitable.
    *   *Dose example (for 2-3 months infant)*: Paracetamol 60 mg or Ibuprofen 50 mg.
    *   Advise parents not to wrap the child in more clothes than usual.
*   **BCG site reaction**:
    *   Reassure the mother that a small ulcer will occur.
    *   Advise leaving the ulcer uncovered. If strictly necessary, it may be covered with a dry dressing only.

#### Prevention: Recognizing Contraindications to Immunization
Administering vaccines appropriately and observing contraindications are vital to preventing severe AEFIs. Every child has a right to immunization, and withholding it for common minor illnesses is a poor practice leading to missed opportunities.

*   **Absolute Contraindications**:
    *   Severe allergic reaction or anaphylaxis to a previous dose.
    *   Encephalopathy occurring within 7 days or convulsions within 72 hours of a previous DPT injection are absolute contraindications to further doses of DPT. In such cases, DT vaccine should be substituted.
    *   Recurrent convulsions or an active, unstable neurological disease of the [[central nervous system]] (contraindicates DPT).
    *   Known [[AIDS]] or symptomatic [[HIV  AIDS|HIV infection]] with severe immunosuppression (contraindicates live vaccines like BCG and Measles).
*   **Precautions/False Contraindications**:
    *   A good clinical rule to follow is: *There are no contraindications to immunization of a sick child if the child is well enough to go home*.
    *   If a child has [[Epidemiology & control of acute diarrheal disease|diarrhea]] and is due for OPV, administer the dose but do not count it. Ask the mother to return in 4 weeks for an extra, counted dose of OPV.
    *   Vaccines should be delayed for 3–11 months after the administration of [[Immunoglobulins|intravenous immunoglobulin]] (IVIG), blood, or blood products.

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
