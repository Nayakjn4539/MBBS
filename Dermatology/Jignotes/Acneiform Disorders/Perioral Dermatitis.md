---
status: pending
tags: []
subject: Dermatology
topic: Acneiform Disorders
up: 196
---

# Perioral Dermatitis

*(Note: While the foundational clinical points below are drawn from the provided sources, additional comprehensive medical details regarding pathogenesis and management have been included to ensure this note is fully exam-ready. Please independently verify the external information provided.)*

#### Definition and Classification
*   **Perioral dermatitis** is a chronic, inflammatory acneiform disorder. 
*   Although it has historically been classified alongside **rosacea variants**, its specific distribution, signs, and symptoms are distinctly different, warranting its classification and discussion as a separate clinical entity.

#### Etiology and Triggers
*   **Corticosteroids**: The most significant and well-documented trigger. The application of these agents to the face is a notorious cause of the condition.
*   *Additional Triggers (External Info)*: The use of fluorinated toothpaste, heavy cosmetics, thick moisturizers, and hormonal fluctuations can also precipitate or exacerbate the disease.

#### Clinical Features
*   **Morphology**: Characterized by the eruption of numerous tiny **papules**. 
    *   *External Info:* These lesions frequently present as papulopustules or minute vesicles arising on an erythematous base.
*   **Distribution**: The lesions are densely clustered around the mouth. 
    *   *External Info:* The rash classically exhibits **vermilion border sparing** (a distinct, narrow, pale zone of unaffected skin immediately surrounding the lips). The eruption can occasionally spread to the perinasal areas or periorbital areas.
*   **Symptoms**: 
    *   *External Info:* Patients typically complain of a burning or stinging sensation rather than severe pruritus (itching).

> [!warning] Diagram Alert
> Illustration of a patient's lower face showing tiny red papules and pustules clustered around the mouth, explicitly highlighting a clear, unaffected pale ring immediately surrounding the lips to demonstrate vermilion border sparing.

#### Differential Diagnosis
To accurately diagnose perioral dermatitis, it must be distinguished from similar facial acneiform disorders.

| Feature | Perioral Dermatitis | [[Acne Vulgaris]] | [[Rosacea]] |
| :--- | :--- | :--- | :--- |
| **Primary Lesions** | Tiny papules, papulopustules | Comedones, papules, pustules, cysts | Erythema, telangiectasia, papules |
| **Comedones** | Absent | Present | Absent |
| **Distribution** | Around the mouth | Face, shoulders, upper chest, back | Central convexities of the face (cheeks, nose) |
| **Steroid Association** | Strongly triggered by topical corticosteroids | Triggered by systemic/topical steroids | Exacerbated by topical steroids |

#### Treatment Strategy *(External Info)*
*   **Zero Therapy**: The most crucial initial step is the immediate and complete cessation of all topical corticosteroids, cosmetics, and heavy moisturizers. 
    *   *Clinical Pearl:* Warn the patient that they will likely experience a rebound flare upon steroid withdrawal before the condition begins to improve.
*   **Topical Agents**: First-line topical treatments include topical metronidazole, topical erythromycin, or calcineurin inhibitors like topical pimecrolimus.
*   **Systemic Agents**: For moderate, severe, or refractory cases, oral antibiotics such as [[doxycycline]], [[minocycline]], or tetracycline are prescribed for a course of 4 to 8 weeks to utilize their anti-inflammatory properties.

#### 🧠 Mnemonic for Perioral Dermatitis
Remember **"PERI"**:
*   **P** - **Papules** (numerous and tiny, located around the mouth)
*   **E** - **Erythematous base**
*   **R** - **Restrict steroids** (Topical steroids are the classic cause!)
*   **I** - **Involves perioral area, spares vermilion border**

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
