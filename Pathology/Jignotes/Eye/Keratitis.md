---
status: pending
tags: []
subject: Pathology
topic: Eye
up: 1083
---

# Keratitis

### Keratitis and Corneal Inflammation 

Keratitis refers to the inflammation of the [[cornea]], which forms the clear, anterior portion of the outer layer of the eye. While there are many infectious and non-infectious causes of corneal inflammation, the most highly tested and pathognomonic manifestations relate to [[congenital syphilis]] and autoimmune conditions like [[Sjögren syndrome]].

---

### 1. Interstitial Keratitis

[[Interstitial keratitis]] is a classic, late-stage manifestation of congenital syphilis, an infection transmitted transplacentally from an infected mother to the fetus. 

#### Pathogenesis and Clinical Features
*   **Etiology:** Late manifestation of untreated congenital syphilis. 
*   **Ocular Changes:** It is characterized by chronic inflammation of the corneal stroma. In addition to interstitial keratitis, the patient frequently develops other ocular abnormalities such as choroiditis and abnormal retinal pigmentation.
*   **Syndromic Presentation:** It is a hallmark component of **[[Keratitis#Hutchinson's Triad|Hutchinson's triad]]**, which represents the late clinical manifestations of the disease.

> [!warning] Diagram Alert
> Flowchart illustrating the components of Hutchinson's triad in congenital syphilis

#### Hutchinson's Triad
The classic triad includes the following defining features:
1.  **Interstitial keratitis:** Leading to visual impairment and corneal scarring.
2.  **Hutchinson teeth:** Abnormal dentition characterized by small, widely spaced incisors that are shaped like a screwdriver or a peg, often presenting with distinct notches in the dental enamel.
3.  **Eighth-nerve deafness:** Sensorineural hearing loss due to the involvement of the vestibulocochlear nerve. 

> **Mnemonic for Hutchinson's Triad:** 
> **HID** your syphilis! 
> *   **H**utchinson's teeth
> *   **I**nterstitial keratitis
> *   **D**eafness (Eighth-nerve)

---

### 2. Keratoconjunctivitis

Keratoconjunctivitis involves concurrent inflammation of both the cornea and the conjunctiva. It is a hallmark manifestation of specific autoimmune conditions.

#### Association with Sjögren Syndrome
*   **Pathogenesis:** Sjögren syndrome is characterized by the autoimmune destruction of exocrine glands, prominently affecting the lacrimal glands. 
*   **Clinical Presentation:** The destruction of lacrimal glands leads to a severe decrease in tear production, resulting in "dry eyes" (keratoconjunctivitis sicca). Patients complain of marked eye discomfort, blurred vision, burning, and severe itching.
*   **Complications:** The loss of the protective, lubricating tear film significantly predisposes the eye to secondary bacterial or viral infections and the formation of corneal ulcers.

---

### Summary Table: Key Corneal Inflammations

| Feature | Interstitial Keratitis | Keratoconjunctivitis |
| :--- | :--- | :--- |
| **Primary Etiology** | Infectious (Congenital syphilis) | Autoimmune (Sjögren syndrome) |
| **Pathogenesis** | Late manifestation of treponemal infection | Autoimmune destruction of lacrimal glands |
| **Associated Findings** | Hutchinson teeth, Eighth-nerve deafness, choroiditis | Xerostomia (dry mouth), blurred vision |
| **Major Complications** | Abnormal retinal pigmentation, blindness | Secondary ocular infections, corneal ulcers |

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
