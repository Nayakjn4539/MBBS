---
status: pending
tags: []
subject: Pediatrics
topic: Skin Disorders
up: 524
---

# Pitriasis Rosea

### **Etiology and Pathogenesis**
*   [[Pityriasis rosea]] is a self-limiting inflammatory skin disease.
*   A viral etiology is considered highly likely but remains definitively unproven.
*   The condition may be triggered by the reactivation of human herpes viruses, specifically human herpes virus 7 (HHV-7) and human herpes virus 6 (HHV-6).

### **Epidemiology**
*   The disease is commonly seen during adolescence.

### **Clinical Features**
*   **Herald Patch**: In 80% of cases, the condition begins with a single, large red patch located on the trunk, known as the herald patch.
*   **Secondary Eruption**: Approximately 48 to 72 hours after the appearance of the herald patch, a secondary rash emerges.
*   **Morphology**: The secondary eruption consists of numerous small, oval, rose-pink macules or papules.
*   **Scaling**: The lesions are characteristically wrinkled and feature a collarette of scaling.
*   **Distribution**: The lesions on the trunk typically follow the natural lines of the ribs, resulting in a highly characteristic **‘Christmas tree’ distribution**.
*   **Symptoms**: While often asymptomatic, the eruption may present with a troublesome itch.

> [!warning] Diagram Alert
> Illustration showing the classic 'Christmas tree' distribution of the rose-pink rash along the rib lines on a patient's back, along with an enlarged view of the initial herald patch

### **Course and Prognosis**
*   The condition is benign and self-limiting.
*   The rash naturally remits within 1 to 2 months.

### **Management and Treatment**
*   Because the condition resolves spontaneously, no specific medical treatment is required.
*   If the patient experiences a troublesome itch, symptomatic relief can be provided with the application of aqueous cream.

### **Summary Table**

| **Clinical Feature** | **Description** |
| :--- | :--- |
| **Primary Lesion** | Single large red patch on the trunk known as the herald patch. |
| **Secondary Lesions** | Numerous small oval, rose-pink macules or papules with scaling. |
| **Distribution Pattern** | Follows rib lines forming a **'Christmas tree' distribution**. |
| **Common Triggers** | Reactivation of human herpes viruses (HHV-6, HHV-7). |
| **Management** | Reassurance; aqueous cream for symptomatic relief of itch. |

***

### **Mnemonic**
Remember **"ROSE TREE"** to recall the key facts about Pityriasis Rosea:
*   **R**ose-pink macules
*   **O**val lesions
*   **S**elf-limiting (resolves in 1-2 months)
*   **E**tiology is viral (Reactivation of HHV-6, HHV-7)
*   **T**runk distribution
*   **R**ibs (lesions follow the lines of the ribs)
*   **E**arly Herald Patch (appears 48-72 hours before the rest of the rash)
*   **E**xcessive itch (can be alleviated with aqueous cream)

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
