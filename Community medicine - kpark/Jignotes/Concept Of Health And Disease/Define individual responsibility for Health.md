---
status: pending
tags: []
subject: Community medicine - kpark
topic: Concept Of Health And Disease
up: 4.2
---

# Define individual responsibility for Health

### **Individual Responsibility for Health: The Concept of "Self-Care"**

Although health is universally recognized as a fundamental human right, it is essentially an **individual responsibility**. Health is not a commodity that one person can simply bestow upon another, nor can any community or state health program simply "give" health to its people. In large measure, health must be earned and maintained by the individual by accepting a broad spectrum of responsibilities, collectively known in modern medicine as **Self-Care**.

#### **Definition of Self-Care**
Self-care refers to health activities—including health promotion, maintenance, treatment care, and health-related decision-making—carried out by individuals and families. 
* These are actions people take to promote their own health, prevent their own disease, limit their own illness, and restore their own health. 
* These activities are undertaken *without* professional assistance, although individuals are informed by technical knowledge and skills.

#### **Core Attributes of Self-Care**
The generic attributes of self-care are characterized by its:
1. **Non-professional** character
2. **Non-bureaucratic** nature
3. **Non-industrial** approach
4. **Natural integration** into daily social life

#### **Key Activities Under Individual Responsibility**
Individuals must observe simple rules of behavior to maintain optimal physical, mental, and social well-being. 

**Mnemonic to remember Self-Care Activities:** ***PHIL'S FAME*** 
*(Just remember: Phil got his fame by taking personal responsibility for his health!)*

| Letter | Self-Care Action | Description |
| :--- | :--- | :--- |
| **P** | **P**ersonal hygiene | Attention to bodily cleanliness and sanitation. |
| **H** | **H**abits & Lifestyle | Cultivating positive routines regarding diet, sleep, regular exercise, and weight control. |
| **I** | **I**mmunizations | Proactively accepting vaccinations and specific disease-prevention measures. |
| **L** | **L**imiting spread | Undertaking measures to prevent disease relapse or transmission of infection to others. |
| **S** | **S**creenings | Submitting oneself to selective medical examinations and timely screening procedures. |
| **F** | **F**amily planning | Controlling family size and spacing, which is fundamentally an individual responsibility. |
| **A** | **A**voiding addictions | Strictly avoiding the consumption of alcohol, smoking, and illicit drugs. |
| **M** | **M**edical treatment | Readily accepting and complying with prescribed treatment regimens. |
| **E** | **E**arly reporting | Seeking medical help and reporting promptly when falling sick. |

#### **Clinical & Public Health Relevance**
*   **The Epidemiological Transition:** The shift in global disease patterns from acute infectious diseases to chronic, non-communicable diseases (like diabetes, hypertension, and cardiovascular diseases) makes self-care both a logical necessity and a highly appropriate public health strategy. 
*   **Reducing Healthcare Burden:** By teaching patients self-care techniques (e.g., monitoring their own blood pressure, charting daily weights, and self-monitoring capillary blood glucose levels), the heavy burden on official health services and hospital infrastructure can be drastically reduced.

Ultimately, the core philosophy of individual responsibility dictates that **"health must begin with the individual"**.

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
