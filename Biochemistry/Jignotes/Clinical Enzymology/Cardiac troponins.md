---
status: pending
tags: []
subject: Biochemistry
topic: Clinical Enzymology
up: 136
---
### Cardiac Troponins

Cardiac troponins (cTn) are highly specific and sensitive regulatory proteins involved in muscle contractility. Although traditionally discussed under clinical enzymology alongside enzymes like [[creatine kinase]] (CK) and [[lactate dehydrogenase]] (LDH), **troponins are not true enzymes**. They have become the widely accepted **"gold standard"** cardiac biomarkers for the early detection and diagnosis of acute myocardial infarction (AMI) or ischemic episodes.

#### Structure and Subunits of the Troponin Complex
The troponin complex regulates muscle contraction by mediating the interaction between [[actin]] and [[myosin]]. It is composed of three distinct polypeptide subunits, each serving a specific structural and functional role:

| Subunit | Alternate Name | Function |
| :--- | :--- | :--- |
| **[[Cardiac troponins\|Troponin C]]** | TnC | The **calcium-binding subunit**. It binds intracellular calcium ions to initiate muscle contraction. |
| **Troponin I** | TnI | The **actomyosin ATPase inhibitory subunit**. It prevents muscle contraction in the absence of calcium. |
| **Troponin T** | TnT | The **tropomyosin-binding subunit**. It anchors the entire troponin complex to the [[tropomyosin]] strand on the actin filament. |

*Mnemonic to remember the subunits and their functions:* **CIT**
* **C** = **C**alcium binds here.
* **I** = **I**nhibits contraction.
* **T** = **T**ies to tropomyosin.

> [!warning] Diagram Alert
> structural diagram of the troponin complex showing TnC, TnI, and TnT bound to the tropomyosin-actin filament

#### Cardiac Specificity
While skeletal and cardiac muscles both utilize the troponin system, their genetic expression and amino acid sequences differ, making specific isoforms uniquely identifiable:
*   **[[Cardiac troponins|Cardiac Troponin I]] (cTnI):** Encoded by a specific gene uniquely expressed in the heart. The human cardiac isoform is about 31 amino acids longer than the skeletal muscle isoform, allowing laboratory tests to accurately distinguish cardiac damage from skeletal muscle injury.
*   **Cardiac Troponin T (cTnT):** Has specific cardiac isoforms (such as TnT1 and TnT2) that are highly specific to adult human cardiac tissue. TnT2 is 100% sensitive and 95% specific for detecting [[Myocardial Infarction)\|myocardial infarction]].
*   **Troponin C (TnC):** Since the genes encoding TnC are expressed in both cardiac and skeletal muscle, it lacks the specificity needed for cardiac diagnostics and is **not** used as a cardiac biomarker.

#### Cellular Distribution and Release
In healthy cardiac muscle cells, approximately 95% of cTnI and cTnT are structurally bound within the myofibrils forming the contractile apparatus. The remaining 5% exists as a free, unbound pool in the cell cytoplasm. 
When myocardial ischemia or cellular necrosis occurs (such as during a heart attack), the cardiac cell membranes rupture. The initial rapid rise of troponins in the blood corresponds to the release of the free cytoplasmic pool, followed by a sustained, prolonged release as the structural myofibrils gradually degrade. 

#### Kinetics in Acute Myocardial Infarction
The timeline of troponin release is clinically vital for diagnosing AMI, tracking progression, and differentiating it from other sources of chest pain. 

| Phase | Timeline for Cardiac Troponins | Clinical Significance |
| :--- | :--- | :--- |
| **Onset of Elevation** | 4 to 6 hours after infarction | High sensitivity for early detection of myocardial damage. |
| **Peak Concentration** | 18 to 36 hours after infarction | Used to assess the extent of myocardial necrosis. |
| **Return to Baseline** | 7 to 14 days after infarction | Remains elevated much longer than CK-MB or [[myoglobin]], making it highly valuable for diagnosing a "late presentation" AMI (a patient arriving at the hospital days after the initial chest pain). |

> [!warning] Diagram Alert
> graph showing the time course of cardiac troponin elevation (cTnT and cTnI) in blood plasma following an acute myocardial infarction compared to CK-MB and myoglobin

#### Diagnostic Detection
In the clinical laboratory, circulating cardiac troponins can present in various forms—as free individual subunits, as binary complexes (IC), or as ternary complexes (TIC). They are identified and quantitated utilizing specific immunological assays, primarily:
*   **[[Enzyme-Linked Immunosorbent Assay|ELISA]]** (Enzyme-Linked Immunosorbent Assay)
*   **Immunoturbidimetry**

These tests are now considered the definitive tools for ruling in or ruling out an AMI, particularly when electrocardiogram (ECG) changes are equivocal or non-diagnostic.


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
