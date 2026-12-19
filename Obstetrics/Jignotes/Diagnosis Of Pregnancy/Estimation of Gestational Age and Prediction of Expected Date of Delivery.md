---
status: pending
tags: []
subject: Obstetrics
topic: Diagnosis Of Pregnancy
up: 56
---

# Estimation of Gestational Age and Prediction of Expected Date of Delivery

#### Total Duration of Pregnancy
The total duration of a normal human pregnancy is conventionally considered to be **10 lunar months**, or **9 calendar months and 7 days**. This corresponds to **40 weeks** or **280 days** calculated from the first day of the last menstrual period (LMP). If calculated from the exact day of ovulation or fertilization, the true fetal age duration is approximately **266 days**.

#### Clinical Prediction of Expected Date of Delivery (EDD)

**1. Naegele's Formula**
The most commonly practiced method for predicting the expected date of delivery (EDD) in a clinical setting is Naegele's rule, which uses the patient's LMP.
*   **Calculation:** Add 7 days to the first day of the LMP, and then add 9 calendar months. Alternatively, you can add 7 days to the first day of the LMP and subtract 3 calendar months.
*   **Pre-requisites for Reliability:** For this formula to be highly accurate, the following criteria must be met:
    *   The patient must remember the exact date of her LMP.
    *   She must have a history of normal, regular 28-day menstrual cycles.
    *   There should be no history of taking [[oral contraceptives]] in the 3 months prior to conception.
*   **Adjustments for Irregular Cycles:** If the patient's regular cycle interval is longer than 28 days, the extra days are added to the calculated EDD. Conversely, if the cycle interval is shorter, the lesser days are subtracted.

**2. Date of Single Fruitful Coitus**
If the exact date of a single fruitful coitus is known with absolute certainty (e.g., due to prolonged absence of the partner, sudden death, or instances of rape), the EDD can be reliably predicted by adding **266 days** directly to the date of coitus.

#### Calculation of EDD in [[Assisted Reproductive Technology]] (ART)
In pregnancies achieved through *in vitro* fertilization (IVF), the EDD is calculated based on the exact date of embryo transfer rather than relying on the LMP, providing a highly accurate due date:
*   **Day 3 Embryo Transfer:** EDD = Date of D3 transfer + 263 days.
*   **Day 5 Embryo Transfer (Blastocyst):** EDD = Date of D5 transfer + 261 days.

#### Sonographic Estimation of Gestational Age
When menstrual dates are unknown, unreliable (e.g., conception during [[lactational amenorrhea]] or immediately following oral contraceptive withdrawal), or if there is a discrepancy between the clinical examination and calculated dates, sonography (USG) is the most reliable method for estimating the gestational age. Different biometric parameters are preferred depending on the trimester of the pregnancy.

| Trimester | Best Sonographic Parameter | Notes |
| :--- | :--- | :--- |
| **First Trimester** | Crown-Rump Length (CRL) | Most accurate parameter for overall pregnancy dating. The margin of error is highly precise, typically within ± 3–5 days. |
| **Second Trimester** | Head Circumference (HC) and Biparietal Diameter (BPD) | BPD is highly accurate between 14 to 24 weeks (with a variation of ± 8 days). However, HC is considered more reliable than BPD, as it is unaffected by abnormal head shapes like dolichocephaly (flattened) or brachycephaly (rounded). |
| **Third Trimester** | Femur Length (FL) | The best and most reliable parameter for the estimation of fetal age in the third trimester, especially when the fetal head may be engaged in the pelvis or obscured. |

> [!warning] Diagram Alert
> ultrasound images demonstrating the proper measurement techniques and caliper placements for crown-rump length, biparietal diameter, head circumference, abdominal circumference, and femur length

**Other Important Biometric Parameters:**
*   **Abdominal Circumference (AC):** Measured at the level of the fetal stomach and the umbilical vein. While it is less accurate for gestational age dating compared to head or femur measurements, it is a crucial parameter for estimating fetal weight and diagnosing growth abnormalities like intrauterine growth restriction (IUGR) or fetal macrosomia. 
*   **Estimated Fetal Weight (EFW):** Calculated by combining multiple biometric data points (BPD, HC, AC, and FL) using standardized computer software formulas (e.g., Hadlock or Shepard formulas). The estimated fetal weight is generally expected to be within 10 percent of the actual birth weight.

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
