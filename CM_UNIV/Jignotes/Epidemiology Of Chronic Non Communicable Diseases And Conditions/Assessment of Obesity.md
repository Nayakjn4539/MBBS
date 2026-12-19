---
status: Exam
tags: []
subject: Community medicine
topic: Epidemiology Of Chronic Non Communicable Diseases And Conditions
up: 206
---

# Assessment of Obesity

Obesity is defined as an abnormal growth of adipose tissue due to an enlargement of fat cell size (hypertrophic), an increase in fat cell number (hyperplastic), or a combination of both. Since precise measurement of body fat is clinically difficult, multiple indices are used to assess obesity in populations.

**Mnemonic to remember Assessment Indices:** 
💡 **_B_**_ig_ **_P_**_andas_ **_B_**_reak_ **_L_**_ittle_ **_C_**_hairs_ **_S_**_o_ **_W_**_e_ **_W_**_eep_
*   **B**ody Mass Index (BMI)
*   **P**onderal Index
*   **B**roca's Index
*   **L**orentz's Formula
*   **C**orpulence Index
*   **S**kinfold Thickness
*   **W**aist Circumference
*   **W**aist-to-Hip Ratio / **W**aist-to-Height Ratio

---

#### **1. Body Mass Index (BMI) / Quetelet’s Index**
BMI is the most universally accepted and widely used age-independent index for classifying overweight and obesity in adults. 

*   **Formula:** `BMI = Weight (kg) / Height² (m²)`

**Classification of Adults According to BMI:**

| Classification | Global Population (WHO) | Asian / Indian Population |
| :--- | :--- | :--- |
| **Underweight** | < 18.5 | < 18.5 |
| **Normal** | 18.5 – 24.99 | 18.5 – 22.99 |
| **Overweight** | 25.0 – 29.99 | 23.0 – 24.99 |
| **Obese (Grade I)**| 30.0 – 34.99 | ≥ 25.0 |
| **Obese (Grade II)**| 35.0 – 39.99 | ≥ 27.5 (Action cut-off) |
| **Obese (Grade III)**| ≥ 40.0 (Morbid) | ≥ 32.5 (Bariatric cut-off) |

*Note: Indians have at least 3-5% higher body fat for the same BMI compared to Caucasians, necessitating lower cut-offs for intervention*.

---

#### **2. Other Height-Weight Indices**
When BMI calculation is not readily feasible, other indices are used to estimate ideal body weight.

1.  **Broca’s Index:** The simplest bedside formula to calculate ideal weight.
    *   `Ideal weight (kg) = Height (cm) - 100`
    *   _Example: If height is 160 cm, ideal weight is 60 kg._
2.  **Ponderal Index:** Height divided by the cube root of weight.
    *   `PI = Height (cm) / (Body weight (kg))^3`
3.  **Corpulence Index:** Compares actual weight against the desirable weight.
    *   `CI = Actual Weight / Desirable Weight`
    *   _Normal limit:_ Should not exceed **1.2**.
4.  **Lorentz’s Formula:** Provides gender-specific ideal weight calculation.
    *   `Ideal Weight = [Height (cm) - 100] - [ (Height (cm) - 150) / Factor ]`
    *   *(Factor = 2 for women, 4 for men)*

---

#### **3. Measurement of Subcutaneous Fat**
A large proportion of total body fat is located just beneath the skin. 

*   **Skinfold Thickness (SFT):** This is a rapid, non-invasive method using **Harpenden skin calipers**.
*   **Sites of Measurement (4 sites):** Mid-triceps, Biceps, Subscapular, and Supra-iliac regions.
    *   *Single Best Site:* **_Mid-triceps_** (Values indicating obesity: >18 mm in boys, >32 mm in girls).
    *   *Sum of 4 Sites:* Obesity is indicated if the sum is **> 40 mm in boys** and **> 50 mm in girls**.
*   *Limitation:* Poor repeatability (poor precision) depending on the observer.

---

#### **4. Measurement of Central (Abdominal) Adiposity**
Abdominal fat accumulation is metabolically far more dangerous than peripheral fat (gynoid/pear-shaped obesity). Central adiposity is highly correlated with cardiovascular and metabolic risks.

*   **Waist Circumference (WC):** Measured at the midpoint between the lower border of the rib cage and the iliac crest.

| Population | Cut-off for Males | Cut-off for Females |
| :--- | :--- | :--- |
| **Global (WHO)** | > 102 cm | > 88 cm |
| **Indian** | > 90 cm | > 80 cm |

*(Data derived from)*

*   **Waist-to-Hip Ratio (WHR):** Assesses fat distribution.
    *   Obesity indicated if **WHR > 1.0 in men** and **> 0.85 in women**.
*   **Waist-to-Height Ratio (WHtR):**
    *   Declared by the WHO as the **best indicator of cardiovascular risk**.
    *   It is completely age, sex, and ethnicity independent.
    *   *Cut-off:* **< 0.5** (Values >0.5 indicate significantly increased risk).

---

#### **5. Advanced and Laboratory Methods**
Used predominantly for research and metabolic ward studies. They are highly accurate but too complex for routine epidemiological community surveys.
*   Measurement of Total Body Water
*   Measurement of Total Body Potassium
*   Measurement of Total Body Density (Underwater weighing / Plethysmography)
*   Bio-electrical Impedance Analysis (BIA) and Dual-Energy X-ray Absorptiometry (DEXA)

---

> [!warning] Diagram Alert
> Simple visual illustration demonstrating the measuring landmarks for Waist Circumference (midway between lowest rib margin and iliac crest) and Hip Circumference (maximum protuberance of buttocks) alongside caliper placement for mid-triceps skinfold thickness.

**_Clinical Relevance:_** 
When conducting community screening, identifying individuals with **"Apple-shaped" (central) obesity** is far more critical than **"Pear-shaped" (gynoid) obesity**. Central obesity is a core component of the *Metabolic Syndrome (Syndrome X)*. Intra-abdominal adipocytes are highly sensitive to catecholamines and release massive free fatty acids directly into the portal circulation, precipitating severe insulin resistance, hyperinsulinemia, dyslipidemia, and significantly accelerating the timeline to Coronary Heart Disease (CHD) and Stroke.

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
