---
status: pending
tags: []
subject: Microbiology
topic: Lab Diagnosis Of Bacterial Disease
up: 81
---

# Steps in Urine sample Collection

### Methods of Urine Sample Collection for Bacterial Diagnosis

Proper collection of a `urine sample is the most critical step in the laboratory diagnosis of a Urinary tract infection (UTI). To ensure an accurate diagnosis and prevent contamination by indigenous `urethral flora, specific techniques must be employed based on the patient's clinical condition.

#### 1. Clean Voided Midstream Urine (MSU)

This is the most common and widely used specimen for diagnosing a `Urinary tract infection`. The physiological goal is to flush out the normal `urethral flora` with the initial portion of urine and collect the uncontaminated mid-portion.

**Steps for Collection:**

- **Timing:** The specimen is preferably collected prior to the administration of any `antibiotics.
- **Preparation:** The patient must thoroughly clean the genitalia (`urethral meatus or `glans penis) with soap and water.
- **Positioning:**
  - _Men:_ Instructed to retract the `foreskin.
  - _Women:_ Instructed to keep the `labia apart.
- **Voiding:** The patient allows the first portion of the urine to pass into the toilet. This effectively flushes out the normal resident flora of the urethra.
- **Collection:** Without interrupting the urine flow, the mid-portion of the urine stream is collected directly into a wide-mouthed `sterile container.

**Mnemonic for Midstream Urine Collection:**
**C-P-R**

- **C**lean the genitalia (soap and water).
- **P**ass the initial urine stream into the toilet.
- **R**etain the midstream urine in a `sterile container`.

> [!warning] Diagram Alert
> flowchart showing the sequential steps of clean catch midstream urine collection from cleaning the genitalia to retaining the sample in a sterile container

#### 2. Catheterized Urine Specimen

In `catheterized patients, urine must be collected aseptically to avoid contamination and false-positive culture results.

**Steps for Collection:**

- **Clamping:** Clamp the `catheter tube distally.
- **Disinfection:** Disinfect the designated collection port or the surface of the `catheter tube`.
- **Aspiration:** Aspirate the urine directly from the tube using a sterile syringe.
- **Strict Precaution:** _Never_ collect urine from the `urine bag, as the stagnant urine inside the bag is highly prone to bacterial overgrowth and contamination.

#### 3. Suprapubic Aspiration

This is considered the most ideal and pristine specimen because it completely bypasses the urethra, eliminating any chance of normal flora contamination.

**Steps for Collection:**

- The `urine sample` is aspirated directly from the [[urinary bladder]] by inserting a needle through the suprapubic skin.
- **Indications:** It is highly recommended for `infants, uncooperative individuals, or patients in a [[coma]].

### Summary of Urine Collection Methods

| Collection Method             | Primary Indication                                                          | Key Precaution                                                              |
| :---------------------------- | :-------------------------------------------------------------------------- | :-------------------------------------------------------------------------- |
| **Midstream urine (MSU)**     | Routine outpatient and conscious adult patients                             | Clean genitalia properly; discard the first portion of urine                |
| **Catheter aspiration**       | Patients with an indwelling `urinary catheter                               | Never collect from the `urine bag`; aspirate directly from the clamped tube |
| **Suprapubic aspiration** | `Infants`, comatose patients, or when a strictly sterile sample is required | Invasive procedure requiring direct bladder puncture                        |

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
