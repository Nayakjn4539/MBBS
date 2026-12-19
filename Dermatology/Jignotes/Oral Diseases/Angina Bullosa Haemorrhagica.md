---
status: pending
tags: []
subject: Dermatology
topic: Oral Diseases
up: 311
---

# Angina Bullosa Haemorrhagica

**Angina bullosa haemorrhagica** is an acute, benign condition characterized by the sudden eruption of blood blisters within the [[oral cavity]].

### Clinical Features
* **Presentation:** The disease is marked by the sudden appearance of one or more distinct blood blisters on the oral mucosa.
* **Nature of Lesions:** The mucosal blisters may be recurrent in nature.
* **Most Common Site:** The soft palate is the most frequently affected anatomical location.
* **Demographics:** It predominantly presents in middle-age patients and elderly patients. 

> [!warning] Diagram Alert
> Clinical photograph showing a tense, dark red blood blister located on the soft palate

### Etiology and Associations
* A defining hallmark of **angina bullosa haemorrhagica** is the complete absence of any underlying systemic disease or associated skin disease. 
* It is an isolated phenomenon, which is highly reassuring and helps clinically differentiate it from other severe systemic or autoimmune blistering disorders.

### Management
* **Angina bullosa haemorrhagica** is a benign, self-limiting condition.
* No specific medical treatment or pharmacologic intervention is necessary, as the lesions will safely resolve on their own.

### Summary

| Clinical Parameter | Description |
| :--- | :--- |
| **Primary Lesion** | Blood blisters |
| **Typical Location** | Soft palate |
| **Target Population** | Middle-age patients, elderly patients |
| **Systemic Symptoms** | Absent; no associated systemic disease or skin disease |
| **Treatment Required** | None; condition is self-healing |

### Mnemonic
To easily remember the core concepts of **Angina Bullosa Haemorrhagica**, remember **BASH**:
* **B** - **B**lood blisters (Sudden onset)
* **A** - **A**ging patients (Middle-aged and elderly populations)
* **S** - **S**oft palate (Most common anatomical location)
* **H** - **H**armless (No systemic disease, no treatment needed)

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
