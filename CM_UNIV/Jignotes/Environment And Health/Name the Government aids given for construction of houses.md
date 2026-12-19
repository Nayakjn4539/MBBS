---
status: pending
tags: []
subject: Community medicine
topic: Environment And Health
up: 475
---

# Name the Government aids given for construction of houses

### **Government Aids for Construction of Houses**

Government housing programs in India play a critical role in controlling environmental health hazards by improving living conditions. These programs are broadly classified into two categories: **Public Sector Housing** (primarily for government employees) and **Social Housing Schemes** (assistance for low and middle-income groups). 

#### **Key Organizations Regulating Housing**
The Union Ministry of Works and Housing deals with various aspects of housing through four major organizations:
*   National Buildings Organization (NBO)
*   National Buildings Construction Corporation Ltd.
*   Housing and Urban Development Corporation (HUDCO)
*   Hindustan Housing Factory

---

#### **Major Government Housing Schemes**

Here are the primary centrally sponsored schemes providing financial aid and constructed houses to the underprivileged populations:

| **Scheme Name** | **Target Population** | **Key Features & Benefits** |
| :--- | :--- | :--- |
| **House Site and Construction Assistance** | Shelterless rural poor families. | Part of the *Minimum Needs Programme (MNP)*. <br>• Provides free house sites. <br>• Provides construction assistance utilizing varying proportions of subsidies and loans. |
| **Indira Awas Yojana (IAY)** | Poor segments, specifically Scheduled Castes (SCs), Scheduled Tribes (STs), and freed bonded laborers. | Launched in 1985-86 as part of the Rural Landless Employment Guarantee Programme. <br>• Provides a house with **one room, an attached kitchen, latrine, bathroom, and a smokeless chullah**. <br>• *Funding:* 80% provided by the Center and 20% by the States. |
| **Pradhan Mantri Awas Yojana - Urban (PMAY-U)** | Economically Weaker Section (EWS) and Low Income Groups (LIG), including slum dwellers. | Launched on 25th June 2015 by the Ministry of Housing and Urban Affairs (MOHUA). <br>• Ensures a *pucca* house with basic amenities like a kitchen, safe water supply, electricity, and a toilet. <br>• **Women Empowerment:** Ownership is strictly given in the name of a female member or jointly. Overriding preference is given to widows, single women, minorities, differently-abled persons, and transgenders. |

---

#### **💡 Mnemonic to Remember the Schemes**
To easily remember the core housing schemes provided by the government, remember that even a **"HIP"** needs a house!
*   **H** — **H**ouse Site and Construction Assistance
*   **I** — **I**ndira Awas Yojana (IAY)
*   **P** — **P**radhan Mantri Awas Yojana (PMAY)

---

#### **🩺 Clinical Relevance in Community Medicine**
Housing is an essential part of the total environment of man. Proper implementation of these government aids directly impacts public health by preventing the following:
*   **Respiratory Infections & Tuberculosis:** Reduced by ending overcrowding and promoting proper ventilation through *pucca* housing.
*   **Vector-Borne & Intestinal Diseases:** Subsided by the provision of in-house sanitary latrines and safe water supply in schemes like PMAY and IAY. 
*   **Respiratory Morbidities in Women:** The inclusion of *smokeless chullahs* in IAY greatly reduces indoor air pollution, effectively preventing chronic bronchitis and COPD in women.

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
