---
status: pending
tags: []
subject: Community medicine
topic: Tribal Health In India
up: 434
---

# Name any two strategies for improvement of health

### Strategies for Improvement of Health of Tribal People

To address the unique socio-cultural and geographical challenges faced by tribal populations, the **Expert Committee on Tribal Health** (chaired by Dr. Abhay Bang) formulated specific recommendations. The primary focus is shifting the "centre of gravity" of the healthcare workforce away from top-tier specialists and bringing it *closer to the communities*. 

Here are the major strategies utilized to improve the health of tribal people:

**1. Empowering and Deploying a Local Tribal Health Workforce**
*   **Local Representation:** The healthcare provider should, as far as possible, be a *local tribal* person. This bridges deep-rooted cultural and communication gaps.
*   **Expanded Role for ASHAs:** The Accredited Social Health Activist (ASHA) in tribal areas is given an expanded role. They are expected to perform up to 8 types of functions, dedicating at least 4 hours of work per day. Furthermore, under the Tribal Malaria Action Plan (TMAP), ASHAs are deployed *hamlet-wise* rather than village-wise to ensure deeper reach.
*   **Mid-Level Care Providers:** Creating mid-level healthcare providers through specific bridge courses and deploying them directly at peripheral sub-centres.

**2. Restructuring Health Infrastructure and Incentives**
*   **Incentivizing Doctors:** Substantially increasing the total salary and financial benefits for Medical Officers (MOs) to attract and retain them in remote tribal areas. 
*   **Dedicated Medical Colleges:** Establishing dedicated medical colleges situated specifically in tribal districts, which operate *exclusively* for tribal students residing in scheduled areas.

**3. Disease-Specific Tailored Action Plans**
*   **Mobile Diagnostic Units:** Deployment of **Mobile TB Diagnostic Vans (MTDVs)** equipped with X-ray and sputum microscopy facilities to offer doorstep diagnostic services in extremely hard-to-reach forested and hilly terrains.
*   **Integrating Traditional Healers:** Involving local traditional faith healers, village headmen, and local medical care providers, and equipping them with the relevant logistics to diagnose and treat endemic diseases like malaria.

> [!warning] Diagram Alert
> Flowchart showing the shift in the "Centre of Gravity" of tribal healthcare workforce from top-level specialists down to empowered local tribal ASHAs and Mid-Level Care Providers

***

### 🧠 Mnemonic: T.R.I.B.E.
To easily remember the core strategies for tribal health improvement:
*   **T** - **T**rain and deploy local tribal youth as health workers.
*   **R** - **R**estructure healthcare to be community-centric.
*   **I** - **I**ncentivize Medical Officers to work in remote areas.
*   **B** - **B**roaden the role of ASHAs (e.g., hamlet-wise deployment).
*   **E** - **E**stablish dedicated medical colleges exclusively for tribal students.

***

### 🩺 Clinical Relevance
Tribal populations in India bear a disproportionate **triple burden of disease**. 
1.  High rates of malnutrition and communicable diseases (e.g., they account for 30% of all malaria cases and 50% of malaria mortality despite being only 8.6% of the population).
2.  Rapidly rising non-communicable diseases (e.g., 1 in 4 tribal adults suffers from hypertension).
3.  Mental illnesses and severe addictions (e.g., 72% of tribal men use tobacco and 50% consume alcohol). 

Implementing localized, culturally sensitive strategies ensures that these vulnerable populations receive timely, accessible, and continuous clinical care.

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
