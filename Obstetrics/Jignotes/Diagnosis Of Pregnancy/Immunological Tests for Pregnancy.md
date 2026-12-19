---
status: pending
tags: []
subject: Obstetrics
topic: Diagnosis Of Pregnancy
up: 53
---

# Immunological Tests for Pregnancy

The diagnosis of early pregnancy heavily relies on immunological tests designed to detect the presence of [[human chorionic gonadotropin]] (hCG) in maternal urine or serum. This glycoprotein hormone is produced by the developing [[trophoblast]] following implantation and is an excellent early biochemical marker of pregnancy. 

#### **Principle of Immunological Tests**
These tests utilize specific [[monoclonal antibodies]] directed against the beta-subunit of hCG to prevent cross-reactivity with other structurally similar glycoprotein hormones (like LH, FSH, and TSH). A positive result indicates the presence of hCG, while a negative result indicates its absence.

#### **Types of Immunological Tests**

**1. Enzyme-Linked Immunosorbent Assay (ELISA)**
This is the most common, sensitive, and specific immunological method used in both laboratory settings and clinical practice today.
*   **Mechanism**: It operates on the "sandwich" principle. One monoclonal antibody is used to bind the hCG present in the urine or serum. A second antibody, which is linked to an enzyme (such as [[alkaline phosphatase]]), is then added to "sandwich" the bound hCG. 
*   **Detection**: The presence of the bound complex is detected by a distinct color change after the substrate is added. 
*   **Sensitivity**: ELISA is highly sensitive and specific. It can detect serum hCG levels as low as 1–2 mIU/mL and can turn positive as early as 5 days *before* the first missed menstrual period. Standard urine tests used in clinical practice have a threshold of 20–50 mIU/mL.

**2. Direct Agglutination Test (hCG Direct Test)**
*   **Mechanism**: Latex particles coated with anti-hCG monoclonal antibodies are mixed with the patient's urine sample.
*   **Detection**: If hCG is present in the urine, an agglutination reaction occurs (visible clumping), indicating a positive result. The absence of agglutination indicates a negative test. 
*   **Sensitivity**: The sensitivity of this test is generally around 0.2 IU/mL (which equates to 200 mIU/mL), making it less sensitive than ELISA.

> [!warning] Diagram Alert
> Mechanism of the sandwich enzyme-linked immunosorbent assay (ELISA) on a home urine pregnancy test strip

#### **Home Urine Pregnancy Tests**
Modern over-the-counter home pregnancy testing kits predominantly utilize the sandwich ELISA technique. 
*   **Timing**: They are most commonly and reliably used in the week after the missed menstrual period (at the 4th completed gestational week).
*   **Structure**: The strip contains a [[plasma membrane]] housing three types of antibodies and dyes partitioned into three distinct zones: the reaction zone, the test zone, and the control zone.
*   **Interpretation**: A result is considered positive by the appearance of a line or a dot in a designated color within the test zone, alongside a visible line in the control zone.

#### **Specimen Collection Guidelines**
*   **Preferred Sample**: A first morning urine specimen is highly recommended. The concentration of hCG in the urine is at its peak during this time, reducing the chances of a false-negative result. 
*   **Random Samples**: A random urine sample can be used, but since urine hCG values can be highly variable very early in pregnancy, dilute urine might yield a false-negative result.
*   **Serum Samples**: Estimation of serum hCG levels is the most accurate and sensitive laboratory test for pregnancy confirmation. 

#### **Comparison of Immunological Tests**

| Feature | Direct Agglutination Test | ELISA (Sandwich Assay) |
| :--- | :--- | :--- |
| **Primary Mechanism** | Agglutination of latex particles | Enzyme-linked "sandwich" binding |
| **Specimen Used** | Urine | Urine or Serum |
| **Sensitivity Limit** | 0.2 IU/mL (200 mIU/mL) | 1–2 mIU/mL (Serum); 20–50 mIU/mL (Urine) |
| **Visual Indicator** | Visible clumping | Color change (Line or dot) |
| **Earliest Detection** | Around the time of missed period | Up to 5 days before the missed period |

#### **Clinical Significance of hCG Levels**
Evaluating the quantitative rise of hCG is crucial not just for diagnosing a normal intrauterine pregnancy, but also for identifying pathologies.
*   **Abnormal High/Accelerated Rise**: Suggestive of molar pregnancy, multiple gestation, or [[chromosomal abnormalities]] like Down syndrome.
*   **Abnormal Low/Slow Rise**: Suggestive of an [[ectopic pregnancy]] or a failing pregnancy/missed abortion.

> **Mnemonic for Abnormal High hCG Levels:**
> **"M.A.C."** 
> **M** - **M**olar pregnancy (and **M**ultiple gestation)
> **A** - **A**bnormal chromosomes (Down syndrome)
> **C** - **C**horiocarcinoma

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
