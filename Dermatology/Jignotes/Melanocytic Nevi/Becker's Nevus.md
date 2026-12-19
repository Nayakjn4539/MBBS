---
status: pending
tags: []
subject: Dermatology
topic: Melanocytic Nevi
up: 280
---

# Becker's Nevus

**Becker's Nevus** is an acquired cutaneous condition characterized by localized pigmentation and excessive hair growth. Although often discussed alongside melanocytic nevi, it is essentially a pigmented tissue hamartoma.

#### Clinical Features
*   **Morphology:** Presents as a unilateral, hyperpigmented, and thickened patch or plaque. 
*   **Hair Involvement:** Prominent **[[hypertrichosis]]** (excessive hair growth) within the pigmented area is a hallmark feature.
*   **Onset:** It is an acquired lesion (usually appearing around puberty or adolescence, driven by androgens).
*   **Sites of Predilection:** Most commonly located on the chest wall and upper shoulder.

> [!warning] Diagram Alert
> clinical photograph of a unilateral, hyperpigmented, thickened, and hairy patch located on the upper shoulder and chest wall representing becker's nevus

#### Associations and Syndromes
*   **Becker's Nevus Syndrome:** A rare condition where the cutaneous nevus is accompanied by underlying structural abnormalities, such as ipsilateral breast hypoplasia or skeletal anomalies.
*   **[[Granuloma Annulare]]:** There are documented cases in the literature where granuloma annulare has been found restricted specifically to the site of a Becker's Nevus.

#### Easy to Remember Mnemonic
To remember the key characteristics of Becker's Nevus, use the mnemonic **BECKER**:
*   **B**rown macule/patch (*hyperpigmented*)
*   **E**xtra hair (*hypertrichosis*)
*   **C**hest and shoulder (*most common locations*)
*   **K**inetic growth (*acquired, often thickens over time*)
*   **E**xclusive to one side (*unilateral*)
*   **R**esponds to laser therapy or topical flutamide

#### Management and Treatment
Treatment is typically pursued for cosmetic reasons, as the condition itself is benign. 

| Treatment Modality | Description/Utility |
| :--- | :--- |
| **Ablative Fractional Laser Therapy** | Useful for resurfacing the thickened skin and improving the hyperpigmentation and texture of the lesion. |
| **Topical Flutamide** | An antiandrogen therapy applied directly to the skin; targets the androgen-dependent nature of the hair growth and pigmentation. |
| **Observation** | Appropriate for asymptomatic patients who do not desire cosmetic intervention. |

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
