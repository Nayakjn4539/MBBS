---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 348
---

# Social Security Schemes available for elderly

### **Social Security Schemes and Welfare Measures for the Elderly in India**

Social security for the elderly encompasses welfare services, financial protection, and healthcare mechanisms designed by the state and society to protect senior citizens from the risks of poverty, sickness, and isolation. 

> [!warning] Diagram Alert
> Flowchart depicting the classification of Geriatric Welfare Measures in India into Financial Security, Healthcare, Legal Protection, and Social Support

#### **1. Pension and Financial Security Schemes**
*   <u>**Indira Gandhi National Old Age Pension Scheme (IGNOAPS):**</u> Launched on 19th November 2007 under the National Social Assistance Programme (NSAP). It provides a monthly pension to destitute people **over 65 years of age** living Below Poverty Line (BPL). The central government provides a base monthly pension (e.g., Rs. 200), and state governments are expected to contribute an equal or higher amount.
*   <u>**National Old Age Pension Scheme (NOAPS):**</u> A broader classification covering pensions for people aged 60 years and above among BPL families.
*   <u>**Old Age Social and Income Security (OASIS):**</u> A project launched to comprehensively examine policy questions connected with old-age income security and formulate sustainable pension frameworks.

#### **2. National Policies and Integrated Programmes**
*   <u>**National Policy on Older Persons (1999):**</u> Formulated to ensure the well-being of older persons. 
    *   **Principal areas of intervention:** Financial security, healthcare, nutrition, shelter, education, welfare, and protection of life and property.
    *   **National Council for Older Persons (NCOP):** Constituted specifically to operationalize and monitor this policy.
*   <u>**Integrated Programme for Older Persons:**</u> Provides financial assistance to Panchayat Raj Institutions, Self-Help Groups (SHGs), and Voluntary Organizations for the construction and maintenance of:
    *   Old age homes
    *   Day-care centers
    *   Mobile medical units

#### **3. Health Insurance and Medical Care**
*   **National Programme for Health Care of the Elderly (NPHCE):** A dedicated programmatic framework addressing the specific healthcare needs (preventive, promotive, curative, and rehabilitative) of the geriatric population at primary, secondary, and tertiary levels.
*   **Insurance Schemes:** Dedicated health care is provided to older persons through specific insurance models like **Bhavishya Arogya Mediclaim** and **Rural Group Life Insurance Schemes**.

#### **4. Legal Protection**
*   <u>**The Maintenance and Welfare of Parents and Senior Citizens Act, 2007:**</u> A landmark legislation that makes it legally imperative for adult children and heirs to provide maintenance and look after their elderly parents, preventing neglect and abandonment.

#### **5. Travel and Tax Concessions**
*   **Travel Facilities:** Substantial fare concessions and reserved seating are provided by Indian Railways, Indian Airlines, and various State Transport Corporations.
*   **Tax Benefits:** Special income tax concessions and higher exemption limits are available to elderly citizens to reduce their financial burden.

#### **6. Role of Voluntary Health Agencies (NGOs)**
*   **HelpAge India:** The largest voluntary organization working for disadvantaged older people in India. Their initiatives include:
    *   Free cataract operations
    *   Mobile medicare units
    *   Income generation and micro-credit
    *   "Adopt-a-Gran" (Grandparent) program
    *   Disaster mitigation for the elderly

---

### **Summary of Key Geriatric Welfare Measures**

| **Scheme / Initiative** | **Target Group** | **Primary Benefit / Objective** |
| :--- | :--- | :--- |
| **IGNOAPS** | BPL citizens > 65 years | Monthly financial assistance (Pension) |
| **OASIS Project** | General elderly | Policy framework for long-term income security |
| **Maintenance Act, 2007** | Neglected parents/seniors | Legal right to claim maintenance from adult children |
| **NPHCE** | All senior citizens | Specialized geriatric clinics, wards, and rehabilitation |
| **HelpAge India (NGO)** | Disadvantaged elderly | Mobile medicare, free cataract surgeries, Adopt-a-Gran |

---

### **Mnemonic to Remember Geriatric Social Security**
**"HOPE for the Elderly"**
*   **H** - **H**ealthcare & Health Insurance (*NPHCE, Bhavishya Arogya Mediclaim*)
*   **O** - **O**ld Age Pensions (*IGNOAPS, OASIS*)
*   **P** - **P**olicies & Protection Acts (*National Policy 1999, Maintenance Act 2007*)
*   **E** - **E**xtra Concessions & NGOs (*Travel/Tax concessions, HelpAge India*)

---

**Clinical & Public Health Relevance:**
*India is undergoing a rapid demographic transition. By 2050, the elderly population (over 60 years) is projected to rise to 19% of the total population*. *Without strong social security nets, the increasing prevalence of chronic non-communicable diseases (like cardiovascular diseases, osteoarthritis, and senile dementia) will cause catastrophic out-of-pocket health expenditures and immense psychosocial stress (loneliness and depression). Integrating social security with clinical geriatric care helps limit disabilities and adds "life to years, not merely years to life"*.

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
