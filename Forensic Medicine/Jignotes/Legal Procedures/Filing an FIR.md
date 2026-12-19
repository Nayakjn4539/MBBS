---
status: pending
tags: []
subject: Forensic Medicine
topic: Legal Procedures
up: 8.1
Date: 2026-07-12
Time: 22:45
video link:
---
# Procedure for Filing an FIR and Police Case Investigation

```mermaid
graph TD
    Start([Offence Committed]) --> Type{Classification of Offence}

    %% Cognizable Branch
    Type -->|Cognizable Offence| CogDef[Arrest WITHOUT warrant<br>Sec 2g BNSS / Sec 2c CrPC<br>Ex: Murder, Rape, Dowry Death]
    CogDef --> InfoPolice[Information Given to Police]
    InfoPolice --> FIR[Registration of FIR]
    FIR -.-> POCSO>Special Exception: POCSO Act<br>Mandatory FIR, recorded at residence<br>by female officer]
    FIR --> ArrestNoWarrant[Police Arrest WITHOUT Warrant]

    %% Non-Cognizable Branch
    Type -->|Non-Cognizable Offence| NonCogDef[Arrest WITH warrant only<br>Sec 2o BNSS / Sec 2l CrPC<br>Ex: Simple hurt]
    NonCogDef --> Mag[Complainant Approaches Magistrate]
    Mag --> Warrant[Magistrate Issues Directive/Warrant]
    Warrant --> ArrestWarrant[Police Arrest WITH Warrant]

    %% Investigation Phase
    ArrestNoWarrant --> Inv[Police Investigation Set into Motion]
    ArrestWarrant --> Inv

    Inv --> Inquest[Police Inquest / Panchnama<br>Sec 194 BNSS / Sec 174 CrPC]
    Inquest -.-> InquestDetails>IO informs nearest Exec Magistrate<br>Investigates with 2+ local witnesses 'Panchas'<br>Prepares report on cause/weapon]

    Inv --> MedExam{Medical Examination}

    MedExam --> MedVic[Victim Examination]
    MedVic -.-> VicDetails>By Reg. Medical Practitioner<br>Rape cases Sec 184 BNSS / 164-A CrPC:<br>Must be within 24 hours]

    MedExam --> MedAcc[Accused Examination]
    MedAcc -.-> AccDetails>Sec 53 BNSS / Sec 53 CrPC:<br>Reasonable force allowed<br>Collect trace evidence: blood, semen, DNA]

    %% Doctor's Duties Sub-branch
    MedVic --> DocDuties{Medicolegal Duties of Doctor}
    MedAcc --> DocDuties

    DocDuties --> Duty1[Intimation to Police]
    Duty1 -.-> Duty1a>Must inform foul play: Sec 23 BNSS<br>Failure to inform: Sec 211 BNS<br>False info: Sec 212 BNS]

    DocDuties --> Duty2[Preservation of Evidence]
    Duty2 -.-> Duty2a>Maintain strict chain of custody<br>Destruction of evidence: Sec 238 BNS]

    DocDuties --> Duty3[Dying Declaration]
    Duty3 -.-> Duty3a>Arrange Magistrate<br>If urgent, Doctor records &<br>certifies 'Compos mentis']

    %% Conclusion
    Duty1 --> FinalReport([Submission of Final Report to the Court])
    Duty2 --> FinalReport
    Duty3 --> FinalReport
    Inquest --> FinalReport
```

## Classification of Offences

To fully understand the FIR (First Information Report) process, it is vital to classify offences based on their severity and the police's statutory power to make arrests.

### 1. Cognizable Offence

- **Definition:** An offence in which a police officer is empowered to arrest a person _without_ a warrant from the magistrate.
- **Legal Sections:** Defined under **Section 2(g) BNSS** (formerly **Section 2(c) CrPC**).
- **Procedure:** The victim or informant directly reports the crime to the police station, and an **FIR is registered** immediately.
- **Examples:** Murder, Rape, Dowry death, Dacoity, Attempt to murder.

> **Mnemonic for Cognizable Offences:** **_M_ad _D_ogs _R_un _C_razy**
> 
> - ***M***urder
> - ***D***owry death
> - ***R***ape
> - ***C***ognizable

### 2. Non-Cognizable Offence

- **Definition:** An offence in which a police officer _cannot_ arrest the accused without an explicit warrant from the magistrate.
- **Legal Sections:** Defined under **Section 2(o) BNSS** (formerly **Section 2(l) CrPC**).
- **Procedure:** The injured person or informant must file an affidavit or complaint directly in the Court of a Magistrate. The police cannot register an FIR or initiate an investigation without the Magistrate's direct order.
- **Examples:** Voluntarily causing simple hurt, causing miscarriage without severe intent.

---

## Steps in Police Investigation and Medicolegal Aspects

Once the FIR is filed (in cognizable cases) or the Magistrate issues a directive (in non-cognizable cases), the investigative machinery of justice is set into motion:

- **Registration of FIR:** Information regarding the cognizable offence is recorded by the officer-in-charge of the police station.
    - _Special Exception (POCSO Act):_ In cases of child sexual abuse, it is _strictly mandatory_ for the police to register an FIR. The child's statement can be recorded even at their residence and should preferably be taken by a female police officer not below the rank of sub-inspector.
- **Police Inquest (Panchnama):** Under **Section 194 BNSS** (formerly **Section 174 CrPC**), the Investigating Officer (IO), usually a sub-inspector, immediately informs the nearest Executive Magistrate and proceeds to the crime scene. The IO investigates in the presence of two or more respectable witnesses of the locality (_Panchas_) and prepares the inquest report detailing the apparent cause of death and weapon involved.
- **Medical Examination:**
    - **Victim:** The victim is sent to a registered medical practitioner for physical examination and treatment. In rape cases, under **Section 184 BNSS** (formerly **Section 164-A CrPC**), the examination must be conducted within 24 hours of receiving information of the offence.
    - **Accused:** The police can compel an accused individual to undergo a medical examination—using reasonable force if necessary—under **Section 53 BNSS** (formerly **Section 53 CrPC**) to collect vital trace evidence such as blood, semen, hair, and DNA profiles.

---

## Medicolegal Duties of a Doctor in Police Cases

As a medical expert handling a casualty or death involving a police investigation, you must strictly adhere to the legal protocols:

- **Intimation to Police:**
    - Doctors are legally bound to inform the police about suspected homicidal, suicidal, or foul-play cases under **Section 23 BNSS** (formerly **Section 39 CrPC**).
    - Failure to inform the police is a punishable offence under **Section 211 BNS** (formerly **Section 176 IPC**).
    - Providing false information to shield an offender is punishable under **Section 212 BNS** (formerly **Section 177 IPC** / **Section 193 IPC**).
- **Preservation of Evidence:** The doctor must meticulously collect and preserve trace evidence (e.g., gastric lavage, stained clothing, foreign bodies, bullets) and maintain a strict _chain of custody_. Intentional disappearance or destruction of evidence is a serious crime punishable under **Section 238 BNS** (formerly **Section 201 IPC**).
- **Dying Declaration:** If a patient is in a critical condition as a result of an unlawful act, the doctor must arrange for a Magistrate to record a dying declaration. If the Magistrate cannot arrive in time, the doctor must record it themselves, formally certifying that the patient is in a sound state of mind and fully conscious (_Compos mentis_) before taking the statement.
---
# Zero FIR
A **Zero FIR** refers to a First Information Report (FIR) that can be filed at any police station, regardless of where the incident occurred or the station's geographical jurisdiction. It is initially registered with the serial number "zero" and is subsequently transferred to the appropriate police station that holds the correct jurisdiction for the investigation. 
- **In Cases of Child Abuse:** Under the Protection of Children from Sexual Offences (POCSO) Act, it is mandatory for police to register an FIR in all cases of child abuse. Furthermore, a child's medical examination can be conducted by the Investigating Officer (IO) even before an FIR is officially registered.
- **In Cases of Sexual Assault:** A survivor has the right to refuse to file an FIR or participate in the police investigation. If a survivor chooses not to file an FIR, they still have the absolute right to receive full medical examination and treatment without denial.
---
```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
