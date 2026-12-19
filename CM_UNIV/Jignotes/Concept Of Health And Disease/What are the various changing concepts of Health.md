---
status: Exam
tags: []
subject: Community medicine
topic: Concept Of Health And Disease
up: 11
---

# What are the various changing concepts of Health

### **CHANGING CONCEPTS OF HEALTH**

Health is not perceived the same way by all members of a community. Over the centuries, the concept of health has continuously evolved from a narrow individual concern to a worldwide social goal encompassing the overall quality of life. 

> [!warning] Diagram Alert
> A flowchart showing the progressive evolution of health concepts: Biomedical Concept -> Ecological Concept -> Psychosocial Concept -> Holistic Concept

#### **1. Biomedical Concept**
*   **Core Idea:** Traditionally, health was simply viewed as the **"absence of disease"**. If an individual was free from disease, they were considered healthy.
*   **Basis:** It is founded entirely on the *"germ theory of disease"*.
*   **Analogy:** This model views the human body as a **machine**, disease as a consequence of the breakdown of the machine, and the doctor’s task as **repairing** the machine.
*   **Drawbacks & Limitations:** 
    *   It strictly minimizes or ignores the role of environmental, social, psychological, and cultural determinants of health.
    *   While successful in treating acute infectious diseases, it proved utterly inadequate to solve major modern health problems like malnutrition, chronic diseases, accidents, drug abuse, mental illness, and environmental pollution.

#### **2. Ecological Concept**
*   **Core Idea:** Health is a **dynamic equilibrium** between man and his environment, whereas disease is a maladjustment of the human organism to the environment.
*   **Dubos's Definition:** "Health implies the relative absence of pain and discomfort and a continuous adaptation and adjustment to the environment to ensure optimal function".
*   **Key Elements:** This concept raises two major issues: an *imperfect man* and an *imperfect environment*. It argues that improvement in human adaptation to natural environments can lead to longer life expectancies even in the absence of modern healthcare delivery services.

#### **3. Psychosocial Concept**
*   **Core Idea:** Health is not only a biomedical phenomenon but is deeply influenced by **social, psychological, cultural, economic, and political factors**.
*   **Key Shift:** This concept forced the medical world to recognize that health is both a *biological* and a *social* phenomenon.

#### **4. Holistic Concept**
*   **Core Idea:** It is a **synthesis of all the above concepts**.
*   **Philosophy:** It recognizes the combined strength of social, economic, political, and environmental influences on health. Health is viewed as a unified or multidimensional process involving the well-being of the whole person in the context of their environment.
*   **Ancient Correlation:** It perfectly corresponds to the view held by the ancients that health implies a *"sound mind, in a sound body, in a sound family, in a sound environment"*.
*   **Multisectoral Approach:** It implies that all sectors of society—agriculture, animal husbandry, food, industry, education, housing, public works, and communications—have a direct effect on health. The emphasis is distinctly placed on the **promotion and protection** of health.

---

### **Mnemonic to remember the Changing Concepts:**
**<u>B</u>ad <u>E</u>xams <u>P</u>rovoke <u>H</u>eadaches**
*   **B** = **B**iomedical Concept
*   **E** = **E**cological Concept
*   **P** = **P**sychosocial Concept
*   **H** = **H**olistic Concept

---

### **Summary of Concepts**

| Concept | Core Theme | Key Metaphor/Focus | Limitations / Features |
| :--- | :--- | :--- | :--- |
| **Biomedical** | Absence of disease | Body as a machine, Doctor as a mechanic | Ignores social, psychological, & environmental factors |
| **Ecological** | Adaptation to the environment | Dynamic equilibrium | Focuses strictly on the man-environment interaction |
| **Psychosocial** | Social & mental well-being | Socio-economic & cultural impact | Acknowledges health is both biological and social |
| **Holistic** | Synthesis of all factors | Sound mind, body, family, & environment | Multisectoral approach; focuses on health promotion |

---

### **Clinical & Public Health Relevance**
The shift from the biomedical to the holistic concept paved the way for modern **Public Health Interventions and Community Medicine**. Treating a patient with Tuberculosis using medications alone (Biomedical) is not enough if they return to an overcrowded, poorly ventilated slum (Ecological) with no income or social support to buy nutritious food (Psychosocial). The **Holistic** approach mandates providing DOTS therapy along with nutritional support, housing improvements, and health education to truly achieve health and prevent disease transmission in the community.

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
