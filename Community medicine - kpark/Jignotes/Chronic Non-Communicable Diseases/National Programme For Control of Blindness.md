---
status: pending
tags: []
subject: Community medicine - kpark
topic: Chronic Non-Communicable Diseases
up: 96.2
Date: 2026-06-19
Time: 20:35
video link:
---
# National Programme for Control of Blindness and Visual Impairment (NPCB&VI)

The **National Programme for Control of Blindness (NPCB)** was launched in the year **1976** as a $100\%$ centrally sponsored programme. It incorporated the earlier Trachoma Control Programme (started in 1968). The programme has since been renamed the **National Programme for Control of Blindness and Visual Impairment (NPCB&VI)** to reflect a comprehensive approach to eye health.

Currently, the funding pattern is shared between the Centre and the States in a $60:40$ ratio, while for North-Eastern and hilly states, the ratio is $90:10$.

### Programmatic Definition of Blindness

- **Previous Definition:** Visual acuity of $< 6/60$ in the better eye with best possible correction (Economic Blindness).
- **Revised Definition (2017):** India changed its four-decade-old definition to align with WHO criteria. Blindness is now defined as **visual acuity of $< 3/60$** in the better eye with best possible correction (or inability to count fingers from a distance of 3 meters).

### Goals and Objectives

The overarching goal is to reduce the prevalence of blindness to **$0.3\%$ by 2020** (from a baseline of $1.4\%$ in 1976).

**Key Objectives (12th Five Year Plan):**

1. **Three Signature Activities:**
    - Perform **66 lakh** cataract operations per year.
    - Conduct **School Eye Screening** and distribute **9 lakh** free spectacles annually to children with refractive errors.
    - Collect **50,000** donated eyes per year for keratoplasty (corneal grafting).
2. Reduce the backlog of avoidable (preventable and curable) blindness at primary, secondary, and tertiary levels.
3. Develop and strengthen the strategy of **"Eye Health for All"** through comprehensive universal eye-care services.
4. Upgrade Regional Institutes of Ophthalmology (RIOs) into Centres of Excellence.
5. Enhance community awareness (IEC) and secure the participation of NGOs and private practitioners.

---

### Core Strategies

To memorize the core strategies of the NPCB&VI, use the mnemonic **CORNEA**:

- **Cataract Surgeries:** Shift from the old "eye camp" approach to a **fixed-facility surgical approach** with Intra-Ocular Lens (IOL) implantation.
- **Outreach & Infrastructure:** Provision of Multipurpose District Mobile Ophthalmic Units and strengthening of infrastructure from PHCs (Vision Centres) up to Medical Colleges.
- **Refractive Errors:** Addressed primarily through the School Eye Screening Programme.
- **NGOs & Public-Private Partnership:** Grant-in-aid provided to NGOs (e.g., ₹750 per cataract surgery, ₹1000 for other major diseases).
- **Eye Banking:** Promotion of hospital retrieval programs and corneal transplantation.
- **Awareness (IEC):** Mass communication and health education for preventive measures.

---

### Organizational Structure

The programme has a highly decentralized administrative and service delivery network.

|Level|Administrative / Implementation Body|Service Delivery Centres|
|:--|:--|:--|
|**Central**|Ophthalmology Section, DGHS, Ministry of Health & Family Welfare|Apex Institutes (e.g., Dr. R.P. Centre, AIIMS, New Delhi)|
|**State**|State Ophthalmic Cell (Merged with State Health Society)|Regional Institutes of Ophthalmology (RIOs), Medical Colleges|
|**District**|District Blindness Control Society (Merged with District Health Society, Headed by District Collector)|District Hospitals (Secondary Level), NGO Eye Hospitals|
|**Sub-District / Peripheral**|Block Medical Officers / Link Workers / Panchayats|Sub-district hospitals, CHCs, Upgraded PHCs (Vision Centres), Mobile Units|

---

### Major Components and Initiatives

#### 1. Cataract Blindness Control

Cataract is the most common cause of blindness in India ($62.6%$).

- **World Bank Assistance (1994-2002):** A massive project targeting 7 states aimed to clear the cataract backlog. It successfully increased IOL implantation rates from $3%$ in 1993 to $75\%$ in 2002.
- **Fixed Facility Approach:** Surgeries are preferentially done in upgraded district hospitals and base hospitals rather than makeshift camps to reduce surgical complications.

#### 2. School Eye Screening (SES) Programme

Uncorrected refractive errors are a leading cause of visual impairment.

- **Target Group:** Middle school children (Classes V–VIII, ages 10–14 years).
- **Screening Mechanism:** Initial screening is done by **trained school teachers** (1 teacher per 150 students).
- **Referral Cut-off:** Children unable to read the $6/9$ line in either eye are referred to a Paramedical Ophthalmic Assistant (PMOA) at the nearest PHC/CHC.
- **Support:** Free corrective spectacles are provided to children from below-poverty-line (BPL) families.

#### 3. Eye Banking and Corneal Blindness

- **Hospital Retrieval Programme:** Focuses on motivating relatives of terminally ill patients or accident victims to donate eyes.
- **Eye Donation Fortnight:** Observed annually from **25th August to 8th September** to generate mass awareness.

#### 4. Vision 2020: The Right to Sight

A global initiative by the WHO and international NGOs to eliminate avoidable blindness by 2020. India is a committed signatory.

- **Indian Target Diseases (7 Conditions):** Cataract, Refractive errors & low vision, Childhood blindness, Trachoma (Focal), Glaucoma, Diabetic retinopathy, and Corneal blindness. _(Note: Global Vision 2020 targets only 5, omitting Glaucoma and Diabetic retinopathy, substituting Onchocerciasis instead)._
- **Four-Tier Structure:**
    - _Centres of Excellence (20)_: Professional leadership, research, standards.
    - _Training Centres (200)_: Tertiary eye care (retinal, corneal surgery).
    - _Service Centres (2000)_: Secondary care, cataract surgery.
    - _Vision Centres (20,000)_: Primary care, refraction, school screening (1 per 50,000 population).

---

**Clinical Relevance:** Community physicians must understand that **$80\%$ of blindness is avoidable (treatable or preventable)**. By actively participating in early case detection—such as referring a diabetic patient for fundus evaluation or administering Vitamin A prophylaxis (a total of 17 lakh IU from 9 months to 5 years) to prevent xerophthalmia—physicians can drastically alter the epidemiological curve of blindness in India. Furthermore, identifying and directing cataract patients to DBCS-empowered District Hospitals ensures they receive safe, subsidized, and high-quality IOL surgical care.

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
