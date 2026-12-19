---
status: pending
tags: []
subject: Obstetrics
topic: Hemorrhage In Early Pregnancy
up: 111
---
# Trimesterwise termination of prenancy

### First Trimester Termination of Pregnancy (< 12 Weeks)
#### Medical Methods
Medical methods are safe, noninvasive, and have minimal complications for early pregnancy termination. 
*   **[[Corticosteroid Antagonists#Mifepristone|Mifepristone]] and [[Misoprostol]] Protocol:** This is the recommended method. Mifepristone (200 mg) is given orally on day 1. After 36-48 hours (day 3), Misoprostol (400 µg orally or 800 µg vaginally) is administered. This combination provides complete abortion in 95% of cases and is approved up to 63 days of pregnancy.
*   **Misoprostol Single Agent:** Misoprostol (200–800 µg vaginally) can be used alone for the first trimester (up to 8–10 weeks of gestation). 
*   **Alternative Combinations:** [[Methotrexate]] and Misoprostol, or Tamoxifen and Misoprostol.

#### Surgical Methods
*   **Menstrual regulation**: Used very early in pregnancy.
*   **Vacuum Aspiration (MVA/EVA):** Manual or electrical vacuum aspiration is highly successful (98–100%) and carries minimal complications. 
*   **[[Medical Termination of Pregnancy (as a measure of population Control)#Suction Evacuation|Suction evacuation]] and/or curettage:** This is considered the most suitable method for first-trimester abortions from 7 weeks to 15 weeks. It is typically performed under local anesthesia or paracervical block.
*   **[[Dilatation and evacuation]] (rapid or slow method)**.

> [!warning] Diagram Alert
> flowchart showing the stepwise management of first-trimester medical vs. surgical abortion

### Second Trimester Termination of Pregnancy (13–20 Weeks)

#### Medical Methods
*   **Mifepristone and Misoprostol Protocol:** The patient is given 200 mg of oral Mifepristone. The patient returns 36 to 48 hours later for 800 µg of vaginal Misoprostol. Thereafter, 400 µg of Misoprostol is given orally every 3 hours up to a maximum of 4 to 5 doses. The mean interval from the start of prostaglandins to fetal expulsion is 5.9 to 9 hours.
*   **[[Prostaglandins]]:** Agents like PGE1 (Misoprostol), 15 methyl PGF2α (Carboprost), and PGE2 (Dinoprostone) can be used intravaginally, intramuscularly, or intra-amniotically.
*   **Oxytocin infusion:** Used with progressively increasing concentrations (from 50 units up to 300 units in 500 mL of normal saline). This is usually preceded by cervical dilatation with Misoprostol or osmotic dilators, and is typically reserved for when standard prostaglandin regimens are unavailable.

#### Surgical and Instillation Methods
*   **Dilatation and evacuation (D&E):** Often performed at 13–14 weeks of gestation.
*   **Intrauterine Instillation of Hyperosmotic Solutions:**
    *   *Intra-amniotic:* Hypertonic urea (40%) or hypertonic saline (20%). 
    *   *Extra-amniotic:* Ethacrydine lactate or Prostaglandins.
    *   *Precautions:* Hypertonic saline is contraindicated in patients with cardiovascular lesions, renal lesions, or severe anemia because of the heavy sodium load. During instillation, if symptoms like acute abdominal pain, headache, thirst, or tingling in the fingers appear, the procedure must be stopped immediately (features of intravascular injection).
*   **Abdominal Hysterotomy:** A major surgical operation performed through a laparotomy.
    *   *Indications:* Prior failed medical termination of pregnancy, cases where D&E cannot be safely performed (e.g., fibroid in the lower uterine segment, uterine anomalies), or patients with a repeatedly scarred uterus with placenta accreta or percreta. 
    *   *Immediate Hazards:* Hemorrhage, shock, anesthetic complications, [[peritonitis]], and intestinal obstruction. It is less commonly done today.

### Complications of Medical Termination of Pregnancy (MTP)

**Medical Abortion Complications**
*   **Hemorrhage:** Heavy or prolonged bleeding is the principal complication, sometimes lasting up to 30 days. 
*   **Gastrointestinal Effects:** Nausea, vomiting, and diarrhea associated with prostaglandins.
*   **Sepsis:** Rare but severe Clostridium sordellii sepsis can occur, leading to multiple organ system failure. 
*   **Incomplete abortion:** May require subsequent surgical evacuation.

**Surgical Abortion Complications**

| **Category** | **Complications** |
| :--- | :--- |
| **Immediate** | Hemorrhage (requiring blood transfusion), cervical laceration, [[uterine perforation]], incomplete abortion, anesthetic complications, and [[shock]]. |
| **Infective** | Endometritis, [[pelvic inflammatory disease]], and [[puerperal sepsis]]. |
| **Delayed / Remote** | [[Cervical incompetence]] (due to lacerations), recurrent abortions, preterm labor, [[ectopic pregnancy]], chronic pelvic pain, and infertility (often secondary to tubal block or [[Ashermann's Syndrome\|Asherman syndrome]]). |
| **Psychological** | Depression, anxiety, and a feeling of guilt. |

**Mnemonic for Immediate Surgical Complications:** **"CHIPS"**
*   **C** - **C**ervical laceration
*   **H** - **H**emorrhage
*   **I** - **I**ncomplete abortion
*   **P** - **P**erforation of the uterus
*   **S** - **S**epsis / Shock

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
