---
status: pending
tags: []
subject: Surgery
topic: Vascular
up: 260.1
Date: 2026-06-22
Time: 12:28
video link:
---
# Layers of Compression Systems

The most clinical and cost-effective compression regimes for managing venous disease and promoting ulcer healing utilize either two-layer compression hosiery or a systematic four-layer compression bandaging technique. These systems are designed to provide sustained, graduated high compression, typically maintaining an ideal interface pressure of 35–40 mmHg for pure venous ulceration. Some techniques aim to achieve up to 45 mmHg and are changed on a weekly basis. 

## 1. The Four-Layer Compression Bandaging System
The four-layer system is highly effective in treating venous ulcers by reducing edema and improving venous return. It is meticulously applied in the following sequence:

1.  **Orthopaedic wool:** This is the foundational layer. It *distributes the pressure* evenly across the limb and reduces undue pressure on prominent or sensitive areas that are highly susceptible to pressure damage. It also serves a secondary function by absorbing any excess exudate that manages to escape the primary wound dressing.
2.  **Cotton crepe:** This second layer functions to smooth out the orthopaedic wool and firmly hold it in its correct anatomical place.
3.  **Elastic bandage:** Acting as the *first true compressive layer*, this provides approximately one-third of the total desired interface pressure applied to the limb.
4.  **Cohesive bandage:** This is the *second compressive layer* and the final wrap. It significantly increases the overall stiffness of the dressing and adds the remaining two-thirds of the required interface pressure. 

> **Mnemonic:** To easily remember the order of the four layers from inside to outside, think of **W**hite **C**ats **E**xert **C**ompression!
> *   **W**hite = **W**ool (Orthopaedic)
> *   **C**ats = **C**repe (Cotton)
> *   **E**xert = **E**lastic bandage
> *   **C**ompression = **C**ohesive bandage

## 2. The Unna Boot (Three-Layered System)
An alternative to standard elastic compression is the **Unna boot**, which provides a largely *nonelastic* compression therapy. It is particularly effective for ambulatory patients, exerting pressure primarily during calf muscle contraction (systole) rather than at rest. 

*   The Unna boot is a **three-layered paste gauze** compression dressing.
*   *Composition:* It contains a soothing and healing mixture of **calamine, zinc oxide, glycerin, sorbitol, gelatin, and aluminium silicate**.
*   *Mechanics:* It features a mainly *inelastic inner component* designed to prevent further skin breakdown, combined with a *partly elastic outer layer wrap*. Like the four-layer bandage, it is typically changed once a week.

## 3. Classification of Compression Garments
When standard compression stockings or hosiery are prescribed (often as a two-layer system or as single garments for maintenance), they are strictly categorized by the interface pressure they exert at the ankle. There are two widely recognized standards:

### British vs. International (European) Standards

| Compression Class | British Standard | International (European) Standard |
| :--- | :--- | :--- |
| **Class I** | 14–17 mmHg | 20–30 mmHg |
| **Class II** | 17–24 mmHg | 30–40 mmHg |
| **Class III** | 24–35 mmHg | 40–50 mmHg |
| **Class IV** | *Not specified* | 50–60 mmHg |

*Note: The choice of compression class depends on the severity of the disease. For instance, symptomatic varicose veins typically require 30 mmHg, whereas a post-phlebitic leg or active venous ulcer often requires 40–45 mmHg. An Ankle-Brachial Pressure Index (ABPI) of less than 0.6 is a strict contraindication for any high-compression therapy, as it can precipitate ischemic tissue damage.*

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
