---
status: pending
tags: []
subject: Dermatology
topic: Acneiform Disorders
up: 192
---

# Acne Conglobata

### Definition
Acne conglobata is an unusually severe and highly inflammatory form of [[acne vulgaris]]. The term "conglobate" refers to the tendency of these lesions to be shaped in a rounded mass. Severe cystic acne is considered the mildest presentation of this spectrum.

> [!warning] Diagram Alert
> illustration showing the progression from multiporous comedones to deep abscesses with interconnecting sinuses and subsequent keloidal bridging scars

### Clinical Features
The morphology of acne conglobata is distinct and highly destructive:
*   **Primary Lesions:** Characterized by numerous, grouped inflammatory nodules, cysts, and large [[abscesses]].
*   **Comedones:** Uniquely features double, triple, or multiporous comedones.
*   **Sinus Tracts:** The abscesses form deep, interconnecting sinuses.
*   **Exudate:** Suppuration is a hallmark of this condition. The cysts are loaded with a thick, yellowish, viscid, stringy, blood-tinged fluid (serosanguinous fluid or pus). If these lesions are incised and drained, they frequently undergo prompt refilling with the exact same material.
*   **Healing and Scarring:** Lesions take months to heal and leave behind pronounced, deep pitted or hypertrophic scars. These scars are often joined by characteristic keloidal bridges.

### Distribution
Lesions are generally more extensive than typical acne and are commonly found on the:
*   Back and shoulders
*   Chest and anterior neck
*   Buttocks
*   Face, specifically the cheeks and forehead

*Note:* Tropical acne, a condition induced by tropical climates, can closely resemble acne conglobata with deep, large, inflammatory nodules localized primarily to the trunk and buttocks.

### Associated Syndromes
Acne conglobata is frequently part of broader systemic or dermatological syndromes:

| Syndrome | Key Components |
| :--- | :--- |
| **Follicular occlusion syndrome** | 1. Acne conglobata<br>2. [[Hidradenitis suppurativa]]<br>3. Dissecting cellulitis of the scalp (or dissecting folliculitis)<br>4. Pilonidal sinus |
| **SAPHO syndrome** | 1. Synovitis<br>2. Acne (including acne conglobata or [[acne fulminans]])<br>3. Pustulosis<br>4. Hyperostosis<br>5. Osteitis |

*Mnemonic to remember the features of Acne Conglobata:* **M.A.S.S.**
*   **M**ultiporous comedones (double/triple)
*   **A**bscesses with interconnecting sinuses
*   **S**evere suppuration (viscid, blood-tinged pus)
*   **S**carring (deep pits, keloidal bridges)

### Treatment
Due to the severe and tissue-destructive nature of the disease, aggressive systemic therapy is warranted.
*   **First-line therapy:** Systemic isotretinoin is the treatment of choice for acne conglobata.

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
