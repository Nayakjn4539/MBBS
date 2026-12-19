---
status: pending
tags: []
subject: Community medicine
topic: International Health
up: 639
---

# List four voluntary health agencies in India

### **Voluntary Health Agencies in India**

Voluntary health agencies are autonomous, non-profit organizations supported primarily by private funds. They play a vital pioneering and supplementary role in advancing public health, health education, research, and legislation. 

Here are four prominent voluntary health agencies functioning in India:

#### **1. Indian Red Cross Society**
Established in 1920, it is one of the most widespread voluntary organizations with a vast network of branches across the nation.
*   *Disaster Relief*: Mobilizes resources immediately during earthquakes, floods, droughts, and epidemics.
*   *Maternal and Child Welfare*: Administers and funds a large number of MCH centers and provides technical advice.
*   *Armed Forces Assistance*: Cares for the sick and wounded; maintains the 'Red Cross Home' in Bangalore for permanently disabled ex-servicemen.
*   *Medical Supplies*: Distributes milk powder, medicines, and vitamins to hospitals and orphanages.
*   *Blood Banks & First Aid*: Pioneers in promoting voluntary blood donation and training individuals in first aid and home nursing (via the St. John Ambulance Association).
*   *Clinical Relevance*: Plays a critical supportive role in emergency trauma care and communicable disease outbreak containment by ensuring blood and medical supply chains.

#### **2. Hind Kusht Nivaran Sangh**
Founded in 1950, it was formerly known as the Indian Council of the British Empire Leprosy Relief Association (B.E.L.R.A.).
*   *Financial Assistance*: Provides grants to various leprosy homes and clinics.
*   *Health Education*: Produces publications, posters, and publishes a quarterly journal called *'Leprosy in India'*.
*   *Training & Rehabilitation*: Trains medical workers and physiotherapists to manage leprosy patients.
*   *Research*: Conducts field investigations and organizes All-India Leprosy Workers Conferences.
*   *Clinical Relevance*: Vital for reducing the social stigma of leprosy, supporting reconstructive surgeries, and enabling community-level disability limitation.

#### **3. Indian Council for Child Welfare (ICCW)**
Established in 1952 and affiliated with the International Union for Child Welfare.
*   *Core Objective*: Secures opportunities and facilities by law to ensure children develop physically, mentally, morally, spiritually, and socially in a healthy manner.
*   *Advocacy*: Promotes conditions of freedom and dignity for children.
*   *Network*: Operates through a widespread network of State and District Councils across the country.

#### **4. Tuberculosis Association of India**
Formed in 1939 with branches in all Indian states.
*   *Fundraising*: Organizes the annual **T.B. Seal campaign** to raise funds for anti-tuberculosis work.
*   *Training*: Trains doctors, health visitors, and social workers in specialized anti-tuberculosis strategies.
*   *Institution Management*: Manages major institutions like the New Delhi Tuberculosis Centre and the Lady Linlithgow Sanatorium at Kasauli.
*   *Clinical Relevance*: Directly supplements the National Tuberculosis Elimination Programme (NTEP) by improving case finding, patient education, and directly observed therapy compliance.

---

### **Mnemonic to Remember the Agencies**
To easily remember these 4 major agencies in the exam, use the funny mnemonic:
**"<u>R</u>am <u>H</u>as <u>I</u>ndian <u>T</u>ea"**
*   **R** = **R**ed Cross Society (Indian)
*   **H** = **H**ind Kusht Nivaran Sangh
*   **I** = **I**ndian Council for Child Welfare
*   **T** = **T**uberculosis Association of India

---

> [!warning] Diagram Alert
> A radial flowchart showing the core functions of the Indian Red Cross Society bridging out to Disaster Relief, Maternal & Child Health, Armed Forces Support, and Blood Banks/First Aid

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
