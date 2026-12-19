---
status: pending
tags: []
subject: Community medicine - kpark
topic: National Health Programmes
up: 100.9
Date: 2026-06-19
Time: 20:38
video link:
---
# National Tobacco Control Programme (NTCP)

The **National Tobacco Control Programme (NTCP)** was launched by the Government of India in **2007-08** (during the 11th Five Year Plan). It was established to facilitate the effective implementation of the Tobacco Control Laws, bring about greater awareness regarding the harmful effects of tobacco, and fulfill India's obligations under the WHO Framework Convention on Tobacco Control (WHO-FCTC).

### 🎯 Aims and Objectives

- To create widespread awareness about the harmful effects of tobacco consumption.
- To reduce the production and supply of tobacco products.
- To ensure effective implementation of the provisions under **COTPA, 2003**.
- To help people quit tobacco use through established tobacco cessation facilities.
- To facilitate WHO-FCTC guidelines implementation.

---

### 📜 COTPA 2003: The Legislative Backbone

The success of NTCP relies heavily on the enforcement of **The Cigarettes and Other Tobacco Products (Prohibition of Advertisement and Regulation of Trade and Commerce, Production, Supply and Distribution) Act, 2003** (COTPA).

**Key Provisions of COTPA 2003:**

1. **Prohibition of smoking in public places.**
2. **Prohibition of direct and indirect advertisement** of cigarettes and other tobacco products.
3. **Prohibition of sale to minors** (persons below the age of 18 years).
4. **Prohibition of sale near educational institutions** (within a radius of 100 yards).
5. **Mandatory pictorial warnings:** As of 1st April 2016, 85% of the principal display area on tobacco packs must be covered by health warnings (60% picture and 25% text).
6. **Mandatory depiction** of tar and nicotine contents along with maximum permissible limits.

> **🧠 MNEMONIC: "SAMPLE"** to remember COTPA provisions easily!
> 
> - **S** - **S**moking in public banned
> - **A** - **A**dvertisements banned (direct & indirect)
> - **M** - **M**inors cannot be sold tobacco (< 18 years)
> - **P** - **P**ictorial warnings mandatory (85% display area)
> - **L** - **L**imits of tar & nicotine must be depicted
> - **E** - **E**ducational institutions radius of 100 yards must be tobacco-free

---

### ⚙️ Main Components and Strategies of NTCP

The NTCP integrates multiple strategies at the national, state, and district levels. The following table summarizes the core components of the programme:

|Core Component|Key Interventions & Activities|
|:--|:--|
|**Public Awareness**|Mass media campaigns for awareness building and initiating behavioral change in the community.|
|**Regulatory Capacity**|Establishment of _tobacco product testing laboratories_ to build regulatory capacity as mandated by COTPA 2003.|
|**Health System Integration**|Mainstreaming NTCP components into the primary health care delivery mechanism under the **National Rural Health Mission (NRHM)** framework.|
|**Alternate Livelihoods**|Mainstreaming research and training on _alternate crops and livelihood_ options for tobacco farmers, in collaboration with other nodal ministries.|
|**Surveillance & Monitoring**|Regular monitoring and evaluation through adult tobacco surveys (e.g., GATS) and regular surveillance systems.|
|**Administrative Support**|Setting up dedicated _Tobacco Control Cells_ at the state and district levels for effective implementation.|
|**Capacity Building**|Extensive training of health workers, social workers, NGOs, and school teachers on tobacco control strategies.|
|**School Programmes**|Specialized school awareness programmes for tobacco control targeting the adolescent age group.|
|**Cessation Facilities**|Establishment and provision of _Tobacco Cessation Centres (TCCs)_ to help addicts quit the habit.|

---

### 🏥 Role of Primary Health Centre (PHC) in NTCP

At the grassroots level, the Medical Officer and staff at a PHC have vital responsibilities regarding tobacco control:

- **Awareness:** Spread awareness and health education regarding the ill effects of tobacco use, especially in pregnant females and patients with non-communicable diseases (CVDs, chronic lung diseases, cancers).
- **Brief Advice:** Providing brief, targeted advice on tobacco cessation to all smokers/tobacco users attending the OPD.
- **Tobacco-Free PHC:** Displaying mandatory signage of "No Smoking" and strictly making the PHC campus a tobacco-free zone.

---

### 🩺 Clinical Relevance: Tuberculosis and Tobacco Integration
Tobacco use weakens the immune system and drastically increases the risk of acquiring communicable diseases like Tuberculosis. Under the **National Tuberculosis Elimination Programme (NTEP)**, cross-referral and integration with NTCP are emphasized.

- Almost 38% of TB deaths in India are associated with tobacco use.
- TB prevalence is _3 times higher_ among ever-smokers compared to never-smokers.
- Tobacco use affects microbiological conversion and increases the risk of relapse.

**The "5 R's" Strategy for Tobacco Cessation:** When a patient registers for TB treatment or general OPD, their tobacco use status is recorded. Physicians must actively counsel patients to quit using the **5 R's**:

1. **R**elevance (Why quitting is personally relevant to the patient)
2. **R**isks (Negative consequences of continuing tobacco use)
3. **R**ewards (Health and financial benefits of quitting)
4. **R**oadblocks (Identifying barriers to quitting and offering solutions)
5. **R**epeat (Repeating the cessation advice at every clinical visit)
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
