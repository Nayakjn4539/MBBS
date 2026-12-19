---
status: pending
tags: []
subject: Community Medicine
topic: CONCEPT OF HEALTH & DISEASES
up: 13
---

# Healthy Lifestyles

### Definition
The term **Lifestyle** denotes "the way people live," reflecting a whole range of social values, attitudes, and activities. It is composed of cultural and behavioral patterns and lifelong personal habits (e.g., smoking, alcoholism) that have developed through processes of socialization.

Health is both a consequence of an individual's lifestyle and a factor in determining it.

### Components of a Healthy Lifestyle
A healthy lifestyle includes specific patterns of behavior that promote health and prevent disease. The major components are:

**1. Adequate Nutrition (Dietary Habits)**
*   **Balanced Diet:** Consumption of proper proportions of carbohydrates, proteins, fats, vitamins, and minerals.
*   **[[Balanced Diet and RDA|Prudent Diet]]:** Essential for preventing Non-communicable diseases (NCDs). It includes:
    *   Reduction of fat intake (saturated fats <10% of total energy).
    *   Reduction of dietary cholesterol.
    *   Increase in complex carbohydrates (vegetables, fruits, whole grains).
    *   Reduction of salt intake (to 5g daily or less).
*   **Eating Habits:** Avoidance of eating between meals, excessive sweets, and refined foods which are relevant to the aetiology of [[Obesity]].

**2. Physical Activity**
*   Sedentary lifestyles are associated with a greater risk of early [[Atherosclerosis|Coronary Heart Disease]] (CHD) and [[Diabetes Mellitus|Diabetes]].
*   **Regular Exercise:** Increases [[High Density Lipoprotein|HDL]] concentration, decreases body weight, and lowers blood pressure. It is a protective factor against unhealthy weight gain.

**3. Sleep and Rest**
*   Adequate sleep is essential for health.
*   **Recommendation:** 7-8 hours of sleep per night is generally advised for adults to maintain mental and physical health.

**4. Personal Hygiene**
*   Includes bathing, clothing, washing hands after toilet, care of nails, feet, and teeth.
*   **Oral Hygiene:** Brushing teeth, rinsing mouth after eating, and regular dental visits.

**5. Avoidance of Addictions**
*   **Smoking:** A major risk factor for lung cancer, CHD, and chronic respiratory diseases.
*   **Alcohol:** Avoidance of harmful use of alcohol is crucial. High intake is an independent risk factor for [[Cardiovascular Diseases|Hypertension]] and CVD.
*   **Drugs:** Avoidance of drug abuse and dependence.

**6. Sexual Behavior**
*   Promiscuity and unsafe sexual practices lead to [[Sexually Transmitted Diseases]] (STDs) and AIDS. Healthy sexual behavior is a key component of a healthy lifestyle.

**7. Mental Health and Spirituality**
*   **Spirituality:** Often described as "will power" or "positive thinking," it helps control desires and emotions, contributing to mental fitness.
*   **Stress Management:** Reduction of stress through modification of personal lifestyle, yoga, and meditation.

### Levels of Prevention Related to Lifestyle

| Level of Prevention | Focus | Strategy |
| :--- | :--- | :--- |
| **[[Levels of Prevention\|Primordial Prevention]]** | Prevention of the *emergence* of risk factors in populations where they have not yet appeared. | Discouraging children from adopting harmful lifestyles (e.g., smoking, eating patterns) through individual and mass education. |
| **Primary Prevention** | Action taken prior to the onset of disease. | **Health Promotion:** Behavioral changes and lifestyle reforms. <br> **Population Strategy:** Shifting the risk-factor distribution of the whole population. |

### Clinical Relevance: "Lifestyle Diseases"
Many modern diseases are termed "Lifestyle Diseases" or "Man-made diseases" because they are primarily caused by unhealthy behavioral choices.

*   **Cardiovascular Diseases (CVD):** Hypertension, Coronary Heart Disease, Stroke.
*   **Obesity:** Caused by overnutrition and physical inactivity.
*   **Cancer:** Specifically lung cancer (smoking) and oral cancer (tobacco chewing).
*   **Diabetes Mellitus (Type 2):** Strongly linked to sedentary life, diet, and obesity.

> [!warning] Diagram Alert
> Flowchart showing the Web of Causation linking lifestyle factors (smoking, diet, inactivity) to outcomes like Obesity, Hypertension, and CHD

### Mnemonic for Healthy Lifestyle Components
**D-R-E-A-M-S**

*   **D** - **D**iet (Balanced & Prudent)
*   **R** - **R**est & Sleep
*   **E** - **E**xercise (Physical Activity)
*   **A** - **A**ddictions (Avoid Smoking/Alcohol)
*   **M** - **M**ental Health (Stress management)
*   **S** - **S**anitation (Personal Hygiene)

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
---
