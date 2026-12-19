---
status: pending
tags: []
subject: Community medicine - kpark
topic: National Health Programmes
up: 100.2
Date: 2026-03-25
Time: 00:11
video link:
---
# Principles of National Health Programs 
> [!Note] _(Please note: The specific mapping of these broader concepts to these exact headers incorporates some general public health knowledge that goes slightly beyond the explicit definitions in the sources, which you may want to independently verify)._

**1. Professionalism, Integrity and Ethics** The health system must ensure that the common patient is not subjected to irrational or profit-driven medical regimens. This principle demands that a **contemporary code of medical ethics** be rigorously implemented and monitored by regulatory bodies to maintain the highest standards of professional conduct, safety, and integrity in both clinical practice and medical research.

**2. Equity** signifies the equitable distribution of health services, meaning that healthcare must be shared equally by all people irrespective of their ability to pay. It focuses on **minimizing disparities**—such as the rural-urban divide and differences between economic classes—by ensuring that vulnerable, marginalized, and underserved populations have prioritized access to primary health care.

**3. Affordability** Healthcare must be provided at a price the individual and the community can afford without facing financial ruin. This principle heavily emphasizes **reducing poor households' out-of-pocket expenditure**, which is a massive burden that often leads to impoverishment. It involves the provision of cost-free access to essential medicines, diagnostics, and treatment in public facilities, supplemented by financial risk protection and health insurance schemes.

**4. Universality** is the core of Universal Health Coverage (UHC), operating on the mandate that "no one must be left behind". It implies that **every citizen has assured access** to a defined, essential range of quality healthcare services (promotive, preventive, curative, and rehabilitative), medicines, and vaccines, regardless of their income level, social status, gender, caste, or religion.

**5. Patient Centered and Quality of Care** This principle shifts the focus from a purely clinical or programmatic approach to making care **patient-centric** and ensuring continuity of care. It advocates for an acceptable standard of quality, where services are responsive and sensitive to the needs of the community, providing respectful care with privacy and dignity, particularly in vulnerable moments like childbirth.

**6. Accountability** ensures that the government acts as the ultimate guarantor and enabler of health services. It involves the establishment of **transparent policies, public grievance redressal mechanisms, and regular monitoring** (such as Maternal Death Reviews and surveillance) to ensure that the healthcare system is answerable to the community it serves.

**7. Inclusive Partnership** Public health goals cannot be achieved by the government alone; they require the active involvement of various stakeholders. **Inclusive Partnership** means engaging with Non-Governmental Organizations (NGOs), voluntary health agencies, private sector providers, and institutions of civil society. This fosters **Public-Private Partnerships (PPP)** to expand the reach, efficiency, and quality of preventive and curative services.

**8. Pluralism** (or Medical Pluralism) acknowledges the significant supplemental contribution of alternative systems of medicine—such as Ayurveda, Yoga, Unani, Siddha, and Homeopathy (AYUSH). It encourages the **integration of these practitioners** into the overall healthcare delivery system, particularly to increase the reach of basic and preventive healthcare in remote and underserved areas where they enjoy high local acceptance.

**9. Decentralisation (Subsidiarity)** This principle (referred to as **Subsidiarity** in the NHP 2015 Draft) emphasizes shifting the center of gravity of the healthcare system closer to the people. It involves **devolving programs, funds, and decision-making authority** to local self-government institutions, such as Panchayati Raj Institutions (PRIs). Decentralization ensures that health planning is need-based and tailored to the unique socio-cultural and geographical realities of the local community.

**10. Dynamism and Adaptiveness (Learning and Adaptive System)** Referred to as a **Learning and Adaptive System** in the policy draft, this principle recognizes that health needs, diseases, and threats are constantly changing. The healthcare administration must exhibit a dynamic process of change and innovation. It relies heavily on **Health Systems Research and Health Management Information Systems (HMIS)** to continuously collect feedback, monitor progress, and adjust systems and structures accordingly to improve public health outcomes.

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
