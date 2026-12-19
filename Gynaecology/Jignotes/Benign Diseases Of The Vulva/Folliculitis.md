---
status: pending
tags: []
subject: Gynaecology
topic: Benign Diseases Of The Vulva
up: 197
---

# Folliculitis

### Folliculitis (Vulva)

**Definition and Anatomy**
Folliculitis is the inflammation or infection of the hair follicles. In the context of the [[vulva]], this condition primarily affects the **labia majora**, as the outer convex surface of the labia majora is covered with hair follicles. The inner surface of the labia majora and the labia minora lack hair follicles (though they contain sebaceous glands) and are thus not sites for folliculitis.

**Classification**
In the morphological classification of **benign vulvar diseases**, folliculitis is categorized under **Red papules and nodules**.

**Clinical Features**
The condition manifests through specific morphological changes on the vulvar skin:
*   **Lesion Type:** It presents as **red papules** (small, solid elevations) or **pustules**.
*   **Appearance:**
    *   **Papules:** Red, raised areas.
    *   **Pustules:** Small or large blisters filled with pus (white or yellow fluid).
*   **Symptoms:** Patients may experience:
    *   **Pruritus** (itching)
    *   **Pain** or tenderness
    *   Swelling

**Differential Diagnosis**
It is important to distinguish folliculitis from other conditions presenting as red papules or nodules:
*   **[[Furunculosis]]**: A deeper infection of the hair follicle, often evolving into a boil.
*   **[[Hidradenitis suppurativa]]**: A chronic condition involving apocrine glands, leading to deep nodules and scarring.
*   **[[Fox-Fordyce disease]]**: Pruritic papules caused by keratin-plugged apocrine glands, typically on the mons pubis and labia majora.

**Management**
The primary treatment for folliculitis involves medical management to eliminate the infection.

*   **Pharmacotherapy:** **Antibiotics** are the mainstay of treatment for folliculitis.
*   **General Care:** Local hygiene is essential to prevent recurrence and secondary infection.

> [!warning] Diagram Alert
> Illustration of the vulva showing red pustules localized on the hair-bearing areas of the labia majora, distinguishing them from the hairless labia minora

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
