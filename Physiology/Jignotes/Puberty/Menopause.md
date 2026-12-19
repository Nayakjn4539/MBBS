---
status: pending
tags: []
subject: Physiology
topic: Puberty
up: 1001
---

# Menopause

### Menopause (Climacteric)

**Definition and Timing**
*   **Menopause** is the physiological period characterized by the permanent cessation of the [[menstrual cycle]] and normal [[menstruation]].
*   It is clinically diagnosed when a woman experiences **no menstruation for more than one continuous year**.
*   The normal onset typically occurs between the ages of **40 and 50 years**.

**Physiological Mechanism and Hormonal Changes**
*   **Follicular Depletion:** The [[ovaries]] become largely depleted of primordial follicles and eventually fail to respond to the pituitary [[gonadotropins]] ([[Follicle-Stimulating Hormone|FSH]] and [[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]]).
*   **Ovarian Atrophy:** Because of the lack of follicular development, the ovaries shrink in size.
*   **Hormone Decline:** The ovaries cease to secrete functional amounts of [[estrogen]] and [[progesterone]].
*   **Loss of Negative Feedback:** The dramatic drop in circulating estrogen and progesterone removes the negative feedback on the Adrenal Gland and anterior pituitary. 
*   **Surge in Pituitary Hormones:** As a result of absent feedback, the circulating levels of **FSH** and **LH** become significantly elevated.

> [!warning] Diagram Alert
> Line graph depicting the timeline of the menopausal transition, showing the steep decline in circulating estrogen and progesterone levels alongside the corresponding sharp rise in FSH and LH levels

**Clinical Features and Complications**
The systemic decline in estrogen directly causes a variety of short-term and long-term clinical manifestations:

*   **Vasomotor Symptoms:**
    *   **Hot flushes** (or hot flashes): Sudden episodes of flushing, warmth, and redness over the face, neck, and upper chest. These episodes frequently coincide with an Luteinizing Hormone.
    *   [[Tachycardia]] (rapid heart rate) and profuse [[Sweating Mechanism|sweating]].
*   **Genitourinary Changes:**
    *   **Vaginal atrophy** and **uterus atrophy** occur due to the loss of estrogen, which normally maintains the thickness and elasticity of the mucous membranes and smooth muscle in the female reproductive tract.
*   **Psychological and Neurological Symptoms:**
    *   Increased irritation, mood swings, anxiety, and depression.
*   **Long-Term Systemic Risks:**
    *   **[[Osteoporosis]]:** The loss of estrogen severely reduces osteoblastic activity and removes the inhibitory effect on bone-resorbing [[osteoclasts]], leading to decreased bone density and an increased risk of fractures.
    *   **[[Atherosclerosis]]:** The loss of estrogen's protective effects on the [[Lipid Metabolism And Transport|lipid profile]] (it normally maintains higher HDL and lower LDL) increases the risk of [[Cardiovascular Diseases|cardiovascular disease]] and plaque formation in [[blood vessels]].

**Mnemonic for Menopause Symptoms: HAVOCS**
*   **H**ot flushes
*   **A**trophy of Vagina and Uterus
*   **V**asomotor symptoms (sweating, tachycardia)
*   **O**steoporosis
*   **C**oronary disease (Atherosclerosis)
*   **S**wings in mood (depression, irritability)

**Treatment and Management**
*   **Estrogen Therapy / [[Hormone Replacement Therapy]] (HRT):** The primary pharmacological treatment to reduce hot flushes, prevent vaginal atrophy, and alleviate other distressing systemic symptoms. Use is tailored to the patient to balance the relief of symptoms against potential risks.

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
