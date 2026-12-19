---
status: pending
tags: []
subject: Community medicine
topic: Epidemiology Of Communicable Diseases
up: 143
---

### Prevention of Neonatal Tetanus

Neonatal tetanus (NT) is a highly fatal but entirely preventable disease. It is often referred to as the **"8th-day disease"** because symptoms typically begin 3 to 14 days after birth. Prevention relies on a robust three-pronged strategy focusing on maternal immunization, hygienic delivery, and postnatal prophylaxis. 

**Global & National Elimination Goals:**
*   **Global Target:** Reduction of cases to **< 1 per 1,000 live births** in every district.
*   **Indian Elimination Benchmark:** Incidence rate **< 0.1 per 1,000 live births**, > 90% TT2 coverage, and > 75% attended deliveries. India was officially certified as having achieved maternal and neonatal tetanus elimination (MNTE) in **August 2015**.

---

#### 1. Antenatal Prevention: Immunization of Pregnant Women
The most effective way to protect the newborn is by immunizing the mother, allowing protective maternal antibodies to transfer across the placenta to the fetus. 

*   **Unimmunized / Unknown Status:** Give **Two doses** of Tetanus Toxoid (TT) or Td vaccine.
    *   *First Dose:* As early as possible during pregnancy (or between 16–20 weeks).
    *   *Second Dose:* At least 4 weeks after the first dose, and preferably at least 3 weeks prior to delivery.
*   **Previously Immunized (within the last 3 years):** Only **One booster dose** is required. Frequent boosters at every consecutive pregnancy should be avoided to prevent hyperimmunization and side effects.
*   *Golden Rule:* No pregnant woman should be denied a dose of TT/Td even if she presents very late in pregnancy.

#### 2. Intranatal Prevention: Clean Delivery Practices
Since NT primarily occurs when the umbilical cord is cut with unsterilized instruments or dressed with contaminated soil, ash, or cow dung, ensuring a hygienic delivery environment is paramount.

*   **Institutional Deliveries:** Promotion of hospital deliveries through schemes like *Janani Suraksha Yojana (JSY)* and *Janani Shishu Suraksha Karyakram (JSSK)*.
*   **Training of Dais (Traditional Birth Attendants):** Educating them on sterile techniques.
*   **Disposable Delivery Kits (DDK):** Provision of pre-sterilized kits to skilled birth attendants for every home delivery.

**The "7 Cleans" of Safe Delivery**
A strict adherence to aseptic techniques is taught using the "Cleans" framework:

| Category | The "Clean" Rule | Rationale / Detail |
| :--- | :--- | :--- |
| **Core 5 Cleans** | **1. Clean Hands** | Birth attendant must wash hands with soap and water. |
| | **2. Clean Delivery Surface** | Use of a sterile plastic sheet or clean cot. |
| | **3. Clean Cord Cut** | Using a new, sterile razor blade to cut the umbilical cord. |
| | **4. Clean Cord Tie** | Using a sterile, clean thread to ligate the cord. |
| | **5. Clean Cord Stump** | **Nothing** (no cow dung, ash, or applicants) should be applied to the stump. |
| **Added 2 Cleans** | **6. Clean Water** | For washing hands and maternal cleaning. |
| | **7. Clean Towel** | For drying and wrapping the newborn to prevent hypothermia. |

> **💡 Mnemonic to remember the Core 5 Cleans: "C-L-E-A-N"**
> *   **C**ut (Clean blade)
> *   **L**igate (Clean tie)
> *   **E**nvironment (Clean delivery surface)
> *   **A**pplicant-free (Clean cord stump)
> *   **N**eat Hands (Clean hands)

#### 3. Postnatal Prevention: Care for the "At-Risk" Infant
If a mother missed her antenatal care and the infant is born to an unimmunized or partially immunized mother (especially following an unhygienic home delivery), the infant is at an extremely high risk for NT.

*   **Immediate Action:** Administer **750 IU of Tetanus Antitoxin** (heterologous serum) intramuscularly to the newborn within **6 hours of birth**.

> [!warning] Diagram Alert
> A flowchart illustrating the 3-pronged approach to neonatal tetanus prevention: Antenatal Maternal TT Immunization -> Clean Intrapartum Delivery (7 Cleans) -> Postnatal 750 IU Antitoxin for high-risk unimmunized neonates

**Clinical Relevance:** 
Because *Clostridium tetani* spores are omnipresent in soil and dust and are highly resistant to heat, drying, and disinfectants, tetanus cannot be globally eradicated. Instead, the goal is *elimination as a public health problem*. Ensuring active surveillance, reporting every suspected neonatal death between 3 and 28 days of life, and conducting a 60-day follow-up are critical components of maintaining the elimination status.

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
