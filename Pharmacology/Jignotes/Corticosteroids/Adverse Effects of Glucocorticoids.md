---
status: pending
tags: []
subject: Pharmacology
topic: Corticosteroids
up: 275
---
# Adverse Effects of Glucocorticoids

### Endocrine and Metabolic Effects
The metabolic consequences of [[Glucocorticoids]] are profound and affect multiple organ systems, often leading to a characteristic clinical presentation on long-term use.
*   **[[Cushing Syndrome|Cushing's syndrome]] (Iatrogenic):** Patients often develop a classic "Cushingoid" habitus characterized by truncal obesity, a "moon face" (rounded facial appearance), and a "buffalo hump" (fat deposition in the cervicothoracic region).
*   **[[Diabetes Mellitus|Hyperglycemia]] and Diabetes mellitus:** Steroids stimulate hepatic gluconeogenesis and induce peripheral insulin resistance. This leads to glucose intolerance and can precipitate full-blown Diabetes mellitus in susceptible individuals. 
*   **Hypothalamic-pituitary-adrenal axis (HPA) Suppression:** Chronic administration of exogenous Corticosteroids exerts negative feedback on the hypothalamus and pituitary, decreasing the release of CRH and ACTH. Abrupt cessation can precipitate a life-threatening Adrenal crisis (acute adrenal insufficiency). Doses must always be tapered gradually.
*   **Growth Retardation:** In pediatric patients, long-term use can suppress growth hormone release and directly inhibit bone growth.

### Musculoskeletal Effects
*   **[[Osteoporosis]]:** This is one of the most common and debilitating side effects. Glucocorticoids inhibit osteoblast function, enhance osteoclast activity, and decrease intestinal calcium absorption. This significantly lowers bone mineral density, increasing the risk of pathological fractures.
*   **[[Avascular necrosis]] (Osteonecrosis):** Commonly affects the head of the femur. It presents with severe joint pain and requires prompt orthopedic intervention.
*   **Steroid Myopathy:** Presents as painless, proximal muscle weakness and atrophy (gradual wasting of muscles), primarily affecting the limbs. Note that it causes muscle wasting, *not* muscular hypertrophy.

### Immunologic and Infectious Effects
*   **[[Immunosuppression]]:** Glucocorticoids have potent anti-inflammatory properties but broadly suppress both cell-mediated and humoral immunity.
*   **Increased Risk of Infections:** Patients are highly susceptible to bacterial, viral, and fungal infections. There is a specific risk of reactivation of latent [[Tuberculosis]] and exacerbation of opportunistic infections (e.g., severe fungal infections, herpes simplex).

### Ophthalmic Effects
*   **Cataracts:** Prolonged therapy is strongly associated with the development of bilateral posterior subcapsular Cataracts.
*   **[[Glaucoma]]:** They can cause a moderate-to-marked elevation in intraocular pressure (IOP), leading to secondary open-angle Glaucoma, especially in patients with a positive family history.

### Gastrointestinal Effects
*   **[[Peptic ulcer disease]]:** Glucocorticoids suppress the synthesis of protective gastric prostaglandins. This significantly increases the risk of gastric ulceration, gastrointestinal bleeding, and perforation, especially when co-administered with NSAIDs.

### Dermatological Effects
*   **Skin Atrophy:** Noticeable thinning of the skin, making it fragile and highly prone to bruising and tearing.
*   **Striae:** Development of prominent, purple stretch marks (striae rubrae), mostly on the abdomen and thighs.
*   **Impaired Wound Healing:** Due to suppressed collagen synthesis and fibroblast activity.
*   **Acne and Hirsutism:** Increased body hair growth and acneiform eruptions.

### Central Nervous System and Psychiatric Effects
*   **Behavioral Changes:** Initial use may cause euphoria and hypomania. 
*   **Severe Psychiatric Disturbances:** Chronic use can lead to severe Depression, mood lability, insomnia, agitation, and frank Psychosis (commonly referred to as "steroid psychosis").

### Cardiovascular and Renal Effects
*   **Fluid and Electrolyte Imbalance:** Due to their inherent mineralocorticoid cross-reactivity, Glucocorticoids cause renal sodium and water retention.
*   **[[Cardiovascular Diseases|Hypertension]]:** Secondary to fluid retention and increased vascular reactivity to catecholamines.
*   **[[Hypokalemia]]:** Increased renal excretion of potassium can lead to muscle weakness and cardiac arrhythmias.

> [!warning] Diagram Alert
> Flowchart demonstrating the systemic adverse effects of long-term glucocorticoid therapy categorised by organ systems

---

### Summary Table of Adverse Effects

| Organ System | Major Adverse Effects |
| :--- | :--- |
| **Endocrine** | Cushing's syndrome, Hyperglycemia, Diabetes mellitus, HPA axis suppression |
| **Musculoskeletal** | Osteoporosis, Avascular necrosis, Proximal Myopathy |
| **Ophthalmic** | Posterior subcapsular Cataracts, Glaucoma |
| **Gastrointestinal** | Peptic ulcer disease, GI bleeding |
| **Immunological** | Immunosuppression, Reactivation of latent infections |
| **Dermatological** | Skin thinning, Striae, Impaired wound healing |
| **Psychiatric** | Depression, Psychosis, Insomnia, Euphoria |
| **Cardiovascular** | Hypertension, Oedema, Hypokalemia |

---

### 💡 Mnemonic for Adverse Effects of Glucocorticoids
Remember the word **CUSHINGOID** to recall the major side effects:
*   **C** - **C**ataracts
*   **U** - **U**lcers (Peptic)
*   **S** - **S**kin thinning & Striae
*   **H** - **H**ypertension & Hirsutism
*   **I** - **I**mmunosuppression & Infections
*   **N** - **N**ecrosis of the femoral head (Avascular necrosis)
*   **G** - **G**laucoma & Growth retardation
*   **O** - **O**steoporosis & Obesity (truncal)
*   **I** - **I**mpaired wound healing
*   **D** - **D**iabetes mellitus & **D**epression/Psychosis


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
