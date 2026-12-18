const $ = selector => document.querySelector(selector)
const root = document.documentElement
function themeButton() {
  const night = root.dataset.theme === 'night'
  $('#theme use').setAttribute('href', night ? '#sun' : '#moon')
  $('#theme').setAttribute('aria-label', night ? '切换日间模式' : '切换夜间模式')
}
themeButton()
$('#theme').onclick = () => {
  root.dataset.theme = root.dataset.theme === 'night' ? 'day' : 'night'
  try { localStorage.setItem('theme', root.dataset.theme) } catch {}
  themeButton()
}

// Keep the download links useful even when GitHub's API is unavailable.
const ua = navigator.userAgent
const platform = /Android|iPhone|iPad|Mobile/.test(ua) || (navigator.maxTouchPoints > 1 && /Macintosh/.test(ua)) ? null
  : /Windows/.test(ua) ? ['windows','win','Windows']
  : /Macintosh/.test(ua) ? ['macos','mac','macOS']
  : /Linux.*x86_64/.test(ua) ? ['linux','download','Linux']
  : /Linux.*aarch64/.test(ua) ? ['arm','download','Linux'] : null
if (platform) {
  $('#primary').href = $('#' + platform[0]).href
  $('#primary use').setAttribute('href', '#' + platform[1])
  $('#primary span').textContent = '下载 ' + platform[2] + ' 版'
}
function packages(show) {
  $('#packages').hidden = !show
  $('#choose').setAttribute('aria-expanded', String(show))
}
function menu(show) {
  $('#nav').classList.toggle('open', show)
  $('#menu').setAttribute('aria-expanded', String(show))
}
$('#choose').onclick = () => packages($('#packages').hidden)
$('#menu').onclick = () => menu(!$('#nav').classList.contains('open'))
$('#open-download').onclick = event => {
  event.preventDefault()
  packages(true)
  $('#choose').focus({preventScroll:true})
  $('.download').scrollIntoView({block:'center'})
}
document.addEventListener('click', event => {
  if (!event.target.closest('#choose,#open-download')) packages(false)
  if (!event.target.closest('#menu')) menu(false)
})
document.addEventListener('keydown', event => {
  if (event.key !== 'Escape') return
  if (!$('#packages').hidden) { packages(false); $('#choose').focus() }
  if ($('#nav').classList.contains('open')) { menu(false); $('#menu').focus() }
})
const captions = {
  overview: $('#caption').textContent,
  providers: '按优先级排列供应商的线路，切换前先测试延迟、认证和模型是否可用。',
  models: '查看供应商支持的模型，单独调整上下文窗口和自动压缩上限。',
  router: '可选的本地路由按请求处理故障切换，并尽量让同一会话沿用原线路。',
  usage: '按请求查看 Token、缓存命中和费用，了解哪些会话消耗最多。',
  hosts: '将桌面端已连接的 SSH 主机与本机一起切换，远程主机始终直连。'
}
const preview = $('#screen')
for (const button of document.querySelectorAll('[data-screen]')) {
  button.onclick = () => {
    const name = button.dataset.screen
    $('.switcher [aria-pressed=true]').setAttribute('aria-pressed','false')
    button.setAttribute('aria-pressed','true')
    preview.src = 'assets/' + name + '-dark-zh.png'
    preview.alt = 'Superba ' + button.textContent + '界面'
    $('#caption').textContent = captions[name]
  }
}
const dialog = $('dialog')
$('.frame').onclick = () => {
  $('dialog img').src = preview.src
  $('dialog img').alt = preview.alt
  dialog.showModal()
  dialog.scrollLeft = 0
}
dialog.onclick = event => { if (event.target !== $('dialog img')) dialog.close() }
let timer
$('#copy-btn').onclick = async () => {
  const status = $('.command span')
  try {
    await navigator.clipboard.writeText($('.command code').textContent)
    status.textContent = '已复制'
  } catch {
    const selection = window.getSelection()
    selection.selectAllChildren($('.command code'))
    status.textContent = '已选中，请手动复制'
  }
  clearTimeout(timer)
  timer = setTimeout(() => { status.textContent = '' }, 2200)
}
