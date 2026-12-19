---
status: pending
tags:
  - shifttomain
subject: Community Medicine
topic: HEALTH CARE OF THE COMMUNITY
up: 445
---

# Voluntary Health Agency

### Definition
A Voluntary Health Agency is defined as an organization that is administered by an autonomous board which holds meetings, collects funds for its support chiefly from private sources, and expends money, whether with or without paid workers, in conducting a program directed primarily to furthering public health by providing health services, health education, research, or legislation.

### Key Characteristics
*   **Autonomy:** Administered by an autonomous board.
*   **Funding:** Primarily from private sources/donations.
*   **Goal:** Furthering public health (Service, Education, Research).
*   **Nature:** Non-profit and Non-political.

### Functions of Voluntary Health Agencies
The functions can be remembered using the Mnemonic **SPEED LG**.

*   **S** - **Supplementing** the work of government agencies (filling gaps where government resources are limited).
*   **P** - **Pioneering** new procedures/methods (exploring new ways of doing things, e.g., Family Planning was first started by voluntary agencies).
*   **E** - **Education** of the public (Health education).
*   **E** - **Demonstration** of projects (e.g., Borehole latrines demonstrated by Rockefeller Foundation).
*   **D** - **Disaster** Relief (Mobilizing resources during emergencies).
*   **L** - **Legislation** advancement (Mobilizing public opinion for health laws).
*   **G** - **Guarding** the work of government agencies (acting as a critic and guide).

> **Analogy:** Voluntary health agencies are compared to **"Motor Trucks"** which can penetrate the by-ways, while Official (Govt) agencies are like **"Railway Trunk Lines"** which run on tracks established by law.

---

### Important Voluntary Health Agencies in India

| Agency | Year Est. | Key Activities/Focus Areas |
| :--- | :--- | :--- |
| **[[Indian Red Cross Society]]** | 1920 | • **Relief Work:** Disaster management (floods, earthquakes).<br>• **Milk/Medical Supplies:** For hospitals/orphanages.<br>• **Blood Banks:** Promotion of voluntary blood donation.<br>• **MCH Services:** Maternity and child welfare centers.<br>• **Junior Red Cross:** For youth involvement. |
| **[[Voluntary Health Agency\|Hind Kusht Nivaran Sangh]]** | 1950 | • **Leprosy Control:** Financial assistance to leprosy homes.<br>• **Education:** Publication of "Leprosy in India".<br>• Formerly British Empire Leprosy Relief Association. |
| **Tuberculosis Association of India** | 1939 | • **TB Seal Campaign:** Fundraising.<br>• Training of doctors and health visitors.<br>• Manages institutions like New Delhi TB Centre. |
| **Family Planning Association of India** | 1949 | • **Pioneering work** in propagating family planning.<br>• Running FP clinics. |
| **Indian Council for Child Welfare** (ICCW) | 1952 | • Promotes physical, mental, and social development of children.<br>• Affiliated with the International Union for Child Welfare. |
| **Bharat Sevak Samaj** | 1952 | • Improvement of sanitation in villages.<br>• Helps people achieve health by their own efforts. |
| **Central Social Welfare Board** | 1953 | • Surveying needs of voluntary organizations.<br>• Promoting family and child welfare services in rural areas. |
| **Kasturba Memorial Fund** | 1944 | • Improving the lot of women, especially in villages (Gram Sevikas). |
| **All India Blind Relief Society** | 1946 | • Organizing eye relief camps. |
| **Professional Bodies** | Various | • **IMA** (Indian Medical Association), **TNAI** (Trained Nurses Association of India).<br>• Set standards for professional education and conduct. |

---

### International Voluntary Health Agencies Active in India

| Agency | Focus/Contribution |
| :--- | :--- |
| **Rockefeller Foundation** | • **Public Health & Medical Education.**<br>• Helped establish **All India Institute of Hygiene and Public Health**, Kolkata.<br>• Control of Hookworm disease.<br>• Training and Fellowships. |
| **Ford Foundation** | • **Rural Health Services** & Family Planning.<br>• Helped set up **NIHAE** (National Institute of Health Administration and Education).<br>• Research-cum-action projects (Sanitation/Latrines). |
| **CARE** (Cooperative for Assistance and Relief Everywhere) | • **Nutrition:** Mid-day meal support, ICDS support.<br>• Emergency aid. |
| **[[UNICEF and Other Agencies\|International Red Cross]]** | • Humanitarian service for victims of war.<br>• Disaster relief. |

### Clinical Relevance
*   **Referral:** Doctors must know these agencies to refer patients for social support (e.g., referring a poor TB patient to TB Association or a disabled patient to Red Cross for aids).
*   **Resource Mobilization:** During epidemics or disasters, these agencies provide essential supplies (blood, medicines) that hospitals may lack.
*   **Community Education:** They are vital partners for doctors in spreading health awareness (IEC activities).

> [!warning] Diagram Alert
> Flowchart showing the relationship between Government Health Sector (Public) and Voluntary Health Agencies (Private/NGO) working together towards Community Health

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
