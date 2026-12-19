---
status: pending
tags: []
subject: Community medicine - kpark
topic: Concept Of Health And Disease
up: 9
---
# Concept of Disease and Causation

### Concept of Disease
The term "disease" literally means "without ease" (uneasiness). It is the opposite of ease, indicating that something is wrong with bodily function.

**Distinction between Disease, Illness, and Sickness:**
*   **Disease:** A **physiological or psychological dysfunction**. It refers to a condition of the body, organ, or system in which functions are disrupted or deranged. It is an objective phenomenon.
*   **Illness:** A **subjective state** of the person who feels aware of not being well. It refers to the experience of pain, discomfort, or suffering. A person can have a disease (e.g., early hypertension) without feeling ill.
*   **Sickness:** A state of **social dysfunction**. It refers to the role the individual assumes when ill (the "sick role").

### Evolution of Disease Causation

The concept of how diseases occur has evolved significantly over centuries, moving from supernatural beliefs to scientific theories.

#### 1. Germ Theory of Disease (Monofactorial Causation)
This theory dominated medical thought in the late 19th and early 20th centuries.
*   **Proponents:** Proposed by [[Louis Pasteur]] (1873) and confirmed by [[Robert Koch]] (1877).
*   **Core Concept:** There is a **one-to-one relationship** between a causal agent and a disease. A specific disease is caused by a specific microorganism.
    *   *Model:* **Disease Agent $\rightarrow$ Man $\rightarrow$ Disease**.
*   **Key Principles (Koch's Postulates):** The agent must be:
    1.  **Necessary:** Present in every case of the disease.
    2.  **Sufficient:** Capable of causing the disease whenever it enters the host.
*   **Limitations:**
    *   **Single Cause Fallacy:** It implies that the agent alone causes the disease, ignoring the host and environment.
    *   **Insufficient for Chronic Diseases:** It cannot explain non-communicable diseases (NCDs) like cancer or heart disease which have no specific microbial agent.
    *   **Exceptions:** Even in infectious diseases (e.g., Tuberculosis), not everyone exposed develops the disease, proving the agent is "necessary" but not always "sufficient".

#### 2. The Epidemiological Triad
As the limitations of the Germ Theory became apparent, a broader concept was needed to explain why some exposed individuals get sick while others do not.
*   **Concept:** Disease is the result of an interaction between three factors: **Agent, Host, and Environment**.
*   **Mechanism:** The mere presence of an agent is not enough. Disease occurs when there is an interaction/imbalance between these three components.
*   **Application:** This model is highly effective for Infectious Disease Epidemiology.

> [!warning] Diagram Alert
> Draw a triangle with Agent at the top, Host at one corner, and Environment at the other corner. Arrows should indicate interaction between all three.

| Component | Description | Examples |
| :--- | :--- | :--- |
| **Agent** | The substance (living or non-living) whose presence or absence initiates the disease process. | Bacteria, Viruses, Nutrients, Chemical contaminants, Physical forces. |
| **Host** | The human or animal that affords subsistence or lodgment to an infectious agent. | Age, Sex, Genetics, Immunity, Lifestyle, Nutrition. |
| **Environment** | All external factors (Physical, Biological, Social) surrounding the host. | Climate, Housing, Sanitation, Vectors, Socio-economic status. |

#### 3. Multifactorial Causation
With the decline of infectious diseases and the rise of "modern" diseases (e.g., Coronary Heart Disease, Cancer), the single-cause theory became obsolete.
*   **Proponent:** Originally mooted by **Pettenkoffer** of Munich (1819–1901) but overshadowed by the germ theory at the time.
*   **Core Concept:** Disease is rarely caused by a single agent. It is the outcome of **multiple factors** (social, economic, cultural, genetic, psychological) interacting together.
*   **Risk Factors:** In the absence of a single specific agent, these multiple contributing factors are termed Risk Factors.
*   **Models of Multifactorial Causation:**
    1.  **Web of Causation:**
        *   Proposed by **MacMahon and Pugh**.
        *   Ideally suited for **chronic diseases**.
        *   Shows that disease is the result of a complex network of factors, not a linear chain.
        *   *Clinical Relevance:* Ideally, breaking just **one link** or chain in the web may be sufficient to control the disease.
    2.  **Wheel of Causation (The Epidemiological Wheel):**
        *   Consists of a **Hub** (Host with genetic makeup) and a **Rim** (Environment: Physical, Biological, Social).
        *   De-emphasizes the "Agent" and stresses the **Host-Environment interaction**.
        *   Useful for genetic diseases where the "core" (genetics) is large.
    3.  **Advanced Triangle of Epidemiology:**
        *   Adapts the traditional triad for modern diseases.
        *   **Agent** is replaced by **Causative Factors**.
        *   Includes behavior, lifestyle, and time as crucial elements.

> [!warning] Diagram Alert
> Draw a "Web of Causation" for Myocardial Infarction. Central circle: MI. Radiating lines connecting factors like Stress, Smoking, Obesity, Hypertension, High Cholesterol, Heredity, Lack of Exercise.

### BEINGS Model of Disease Causation
A useful mnemonic to remember the major categories of risk factors in multifactorial causation:

*   **B** - **B**iological and Behavioral factors (Bacteria, viruses, smoking, habits).
*   **E** - **E**nvironmental factors (Physical, social, biological).
*   **I** - **I**mmunological factors (Immunity, anaphylaxis).
*   **N** - **N**utritional factors (Deficiencies, excesses).
*   **G** - **G**enetic factors (Inheritance).
*   **S** - **S**ervices, Social, and Spiritual factors (Access to care, customs).

### **Summary of Transitions**

| Theory                    | Focus                              | Key Limitation                                    |
| :------------------------ | :--------------------------------- | :------------------------------------------------ |
| **Germ Theory**           | Single Agent $\rightarrow$ Disease | Cannot explain NCDs or host resistance.           |
| **Epidemiological Triad** | Agent + Host + Environment         | Primarily for communicable diseases.              |
| **Multifactorial**        | Multiple Risk Factors              | Complex; requires understanding of webs/networks. |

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
