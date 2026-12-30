/* The reviewer form (/review) sends its finished PDF here, to /api/review, and this emails it to Andrew Lee.

   - The mail goes out through Cloudflare (the REVIEW_MAIL binding in wrangler.jsonc). It can go to one address only:
     the "destination_address" there, which must be a verified destination address in Cloudflare's Email Routing.
     To send reviews somewhere else, verify the new address there first, then change it in wrangler.jsonc.
   - Nothing is stored on the site. If the mail cannot be sent, the page gives the reviewer the PDF to email instead.
   - The PDF is made in the reviewer's browser (review-form/review.js). */

export const REVIEW = '/api/review';

const FROM = { email: 'reviews@opensourcenursing.ca', name: 'Textbook reviews' };
const MAX_BYTES = 4 * 1024 * 1024;

export async function review(request, env, url) {
  if (request.method !== 'POST') return answer(405, 'Use the form at opensourcenursing.ca/review.', { Allow: 'POST' });
  if (request.headers.get('Origin') !== url.origin) return answer(403, 'Use the form at opensourcenursing.ca/review.');
  const size = Number(request.headers.get('Content-Length'));
  if (!size || size > MAX_BYTES) return answer(413, 'The review is too large to send.');
  if (env.REVIEW_LIMITER) {
    const who = request.headers.get('CF-Connecting-IP') || 'unknown';
    const { success } = await env.REVIEW_LIMITER.limit({ key: 'review:' + who });
    if (!success) return answer(429, 'Too many tries. Wait a minute, then try again.');
  }

  let form;
  try { form = await request.formData(); } catch (e) { return answer(400, 'The review did not arrive complete.'); }
  if (line(form.get('website'))) return answer(200, '');   // a hidden box that only robots fill in

  const name = line(form.get('name')), email = line(form.get('email')), book = line(form.get('book')), chapter = line(form.get('chapter'));
  const harm = line(form.get('harm')), outcome = line(form.get('outcome')), signoff = line(form.get('signoff'));
  const text = String(form.get('text') || '').slice(0, 400000);
  const pdf = form.get('pdf');
  if (!name || !book || !chapter || !/^[^\s@<>",;]+@[^\s@<>",;]+\.[^\s@<>",;]+$/.test(email) || !pdf || typeof pdf === 'string') {
    return answer(400, 'The review did not arrive complete.');
  }
  const data = await pdf.arrayBuffer();
  if (new TextDecoder('latin1').decode(data.slice(0, 5)) !== '%PDF-') return answer(400, 'The review did not arrive complete.');

  const concern = harm === 'Yes' || harm === 'Not sure';
  try {
    await env.REVIEW_MAIL.send({
      from: FROM,
      to: env.REVIEW_TO,
      replyTo: { email, name },
      subject: (concern ? 'SAFETY CONCERN: ' : '') + (signoff ? 'Textbook review with sign-off, ' : 'Textbook review, ') + book + ', ' + chapter.split(':')[0] + ' (' + name + ')',
      text: name + ' (' + email + ') has reviewed ' + book + ', ' + chapter + '.\n' +
        'Recommendation: ' + (outcome || 'Not answered') + '\n' +
        'Sign-off: ' + (signoff ? 'Yes, ' + signoff : 'No') + '\n' +
        'Risk of patient harm: ' + (harm || 'Not answered') + '\n\n' +
        'The review is attached as a PDF, and its text is below. Reply to this email to write to the reviewer.\n\n' +
        '----------------------------------------\n\n' + text,
      attachments: [{ content: data, filename: fileName(pdf.name), type: 'application/pdf', disposition: 'attachment' }]
    });
  } catch (err) {
    console.error('review form:', err && (err.code || ''), err && err.message);
    return answer(502, '');
  }
  return answer(200, '');
}

// One line of ordinary text, so that nothing typed in the form can add to the headers of the email
function line(value) {
  return typeof value === 'string' ? value.replace(/[\u0000-\u001f\u007f\u2028\u2029]+/g, ' ').trim().slice(0, 200) : '';
}

function fileName(name) {
  const safe = String(name || '').replace(/\.pdf$/i, '').replace(/[^A-Za-z0-9_-]+/g, '_').slice(0, 120);
  return (safe || 'Review') + '.pdf';
}

function answer(status, message, extra) {
  return new Response(JSON.stringify({ ok: status === 200, message }), {
    status,
    headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store', 'X-Robots-Tag': 'noindex', ...extra }
  });
}
